"""
Scheduled Lambda function to check crypto prices and trigger alerts.
This function runs on a schedule (e.g., every 5 minutes) and checks if any
active alerts should be triggered based on current crypto prices.
"""
import json
import boto3
import os
import urllib.request
from datetime import datetime
from decimal import Decimal

dynamodb = boto3.resource('dynamodb')
sns = boto3.client('sns')

table_name = os.environ.get('ALERTS_TABLE', 'CryptoAlerts')
table = dynamodb.Table(table_name)

# CoinGecko API endpoint (free, no API key required)
COINGECKO_API_URL = "https://api.coingecko.com/api/v3/simple/price"


def get_crypto_price(crypto_symbol):
    """
    Fetch current price for a cryptocurrency from CoinGecko API.
    
    Args:
        crypto_symbol (str): Cryptocurrency symbol (e.g., BTC, ETH)
    
    Returns:
        float: Current price in USD, or None if error
    """
    # Map common symbols to CoinGecko IDs
    symbol_to_id = {
        'BTC': 'bitcoin',
        'ETH': 'ethereum',
        'USDT': 'tether',
        'BNB': 'binancecoin',
        'SOL': 'solana',
        'XRP': 'ripple',
        'USDC': 'usd-coin',
        'ADA': 'cardano',
        'DOGE': 'dogecoin',
        'AVAX': 'avalanche-2',
        'SHIB': 'shiba-inu',
        'DOT': 'polkadot',
        'MATIC': 'matic-network',
        'LTC': 'litecoin',
        'UNI': 'uniswap',
        'LINK': 'chainlink',
        'ATOM': 'cosmos',
        'XLM': 'stellar',
        'ALGO': 'algorand',
        'VET': 'vechain'
    }
    
    crypto_id = symbol_to_id.get(crypto_symbol.upper())
    if not crypto_id:
        print(f"Unknown cryptocurrency symbol: {crypto_symbol}")
        return None
    
    try:
        url = f"{COINGECKO_API_URL}?ids={crypto_id}&vs_currencies=usd"
        with urllib.request.urlopen(url, timeout=10) as response:
            data = json.loads(response.read().decode())
            price = data.get(crypto_id, {}).get('usd')
            return price
    except Exception as e:
        print(f"Error fetching price for {crypto_symbol}: {str(e)}")
        return None


def send_sms_notification(phone_number, message):
    """
    Send SMS notification via AWS SNS.
    
    Args:
        phone_number (str): Phone number in E.164 format
        message (str): SMS message content
    
    Returns:
        dict: SNS publish response
    """
    try:
        response = sns.publish(
            PhoneNumber=phone_number,
            Message=message,
            MessageAttributes={
                'AWS.SNS.SMS.SMSType': {
                    'DataType': 'String',
                    'StringValue': 'Transactional'
                }
            }
        )
        print(f"SMS sent to {phone_number}: {response['MessageId']}")
        return response
    except Exception as e:
        print(f"Error sending SMS to {phone_number}: {str(e)}")
        raise


def check_alert(alert, current_price):
    """
    Check if an alert should be triggered based on current price.
    
    Args:
        alert (dict): Alert item from DynamoDB
        current_price (float): Current cryptocurrency price
    
    Returns:
        bool: True if alert should be triggered, False otherwise
    """
    target_price = float(alert['target_price'])
    condition = alert['condition']
    
    if condition == 'above' and current_price >= target_price:
        return True
    elif condition == 'below' and current_price <= target_price:
        return True
    
    return False


def lambda_handler(event, context):
    """
    Main handler for scheduled price checking.
    
    This function:
    1. Fetches all active alerts from DynamoDB
    2. Groups them by cryptocurrency symbol
    3. Fetches current prices from CoinGecko
    4. Checks if any alerts should be triggered
    5. Sends SMS notifications for triggered alerts
    6. Updates alert status in DynamoDB
    """
    try:
        print("Starting price check...")
        
        # Get all active alerts
        response = table.scan(
            FilterExpression='#status = :status',
            ExpressionAttributeNames={
                '#status': 'status'
            },
            ExpressionAttributeValues={
                ':status': 'active'
            }
        )
        
        active_alerts = response.get('Items', [])
        print(f"Found {len(active_alerts)} active alerts")
        
        if not active_alerts:
            return {
                'statusCode': 200,
                'body': json.dumps({
                    'message': 'No active alerts to check'
                })
            }
        
        # Group alerts by cryptocurrency symbol
        alerts_by_crypto = {}
        for alert in active_alerts:
            symbol = alert['crypto_symbol']
            if symbol not in alerts_by_crypto:
                alerts_by_crypto[symbol] = []
            alerts_by_crypto[symbol].append(alert)
        
        # Check each cryptocurrency
        triggered_count = 0
        error_count = 0
        
        for crypto_symbol, alerts in alerts_by_crypto.items():
            print(f"Checking {len(alerts)} alerts for {crypto_symbol}")
            
            # Fetch current price
            current_price = get_crypto_price(crypto_symbol)
            if current_price is None:
                print(f"Could not fetch price for {crypto_symbol}, skipping...")
                error_count += 1
                continue
            
            print(f"Current price for {crypto_symbol}: ${current_price}")
            
            # Check each alert for this cryptocurrency
            for alert in alerts:
                if check_alert(alert, current_price):
                    print(f"Alert triggered: {alert['alert_id']}")
                    
                    # Send SMS notification
                    message = (
                        f"Crypto Alert: {crypto_symbol} has reached ${current_price:.2f}! "
                        f"Your target was ${float(alert['target_price']):.2f} ({alert['condition']})."
                    )
                    
                    try:
                        send_sms_notification(alert['user_phone'], message)
                        
                        # Update alert status to triggered
                        timestamp = datetime.utcnow().isoformat() + 'Z'
                        table.update_item(
                            Key={'alert_id': alert['alert_id']},
                            UpdateExpression='SET #status = :status, triggered_at = :triggered_at, updated_at = :updated_at',
                            ExpressionAttributeNames={
                                '#status': 'status'
                            },
                            ExpressionAttributeValues={
                                ':status': 'triggered',
                                ':triggered_at': timestamp,
                                ':updated_at': timestamp
                            }
                        )
                        
                        triggered_count += 1
                        
                    except Exception as e:
                        print(f"Error processing alert {alert['alert_id']}: {str(e)}")
                        error_count += 1
        
        return {
            'statusCode': 200,
            'body': json.dumps({
                'message': 'Price check completed',
                'active_alerts_checked': len(active_alerts),
                'alerts_triggered': triggered_count,
                'errors': error_count
            })
        }
        
    except Exception as e:
        print(f"Error in price checker: {str(e)}")
        return {
            'statusCode': 500,
            'body': json.dumps({
                'error': 'Internal server error',
                'message': str(e)
            })
        }
