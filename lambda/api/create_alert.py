"""
Lambda function to create a new crypto price alert.
"""
import json
import boto3
import uuid
import os
from datetime import datetime, timezone
from decimal import Decimal

dynamodb = boto3.resource('dynamodb')
table_name = os.environ.get('ALERTS_TABLE', 'CryptoAlerts')
table = dynamodb.Table(table_name)


def lambda_handler(event, context):
    """
    Create a new alert in DynamoDB.
    
    Expected event body:
    {
        "user_phone": "+1234567890",
        "crypto_symbol": "BTC",
        "target_price": 50000,
        "condition": "above"
    }
    """
    try:
        # Parse request body
        body = json.loads(event.get('body', '{}'))
        
        # Validate required fields
        required_fields = ['user_phone', 'crypto_symbol', 'target_price', 'condition']
        for field in required_fields:
            if field not in body:
                return {
                    'statusCode': 400,
                    'headers': {
                        'Content-Type': 'application/json',
                        'Access-Control-Allow-Origin': '*'
                    },
                    'body': json.dumps({
                        'error': 'Invalid request',
                        'message': f'Missing required field: {field}'
                    })
                }
        
        # Validate condition
        if body['condition'] not in ['above', 'below']:
            return {
                'statusCode': 400,
                'headers': {
                    'Content-Type': 'application/json',
                    'Access-Control-Allow-Origin': '*'
                },
                'body': json.dumps({
                    'error': 'Invalid request',
                    'message': 'condition must be either "above" or "below"'
                })
            }
        
        # Validate phone format (basic check)
        if not body['user_phone'].startswith('+'):
            return {
                'statusCode': 400,
                'headers': {
                    'Content-Type': 'application/json',
                    'Access-Control-Allow-Origin': '*'
                },
                'body': json.dumps({
                    'error': 'Invalid request',
                    'message': 'user_phone must be in E.164 format (e.g., +1234567890)'
                })
            }
        
        # Validate target_price
        try:
            target_price = Decimal(str(body['target_price']))
            if target_price <= 0:
                raise ValueError("Price must be positive")
        except (ValueError, TypeError) as e:
            return {
                'statusCode': 400,
                'headers': {
                    'Content-Type': 'application/json',
                    'Access-Control-Allow-Origin': '*'
                },
                'body': json.dumps({
                    'error': 'Invalid request',
                    'message': 'target_price must be a positive number'
                })
            }
        
        # Create alert item
        alert_id = str(uuid.uuid4())
        timestamp = datetime.now(timezone.utc).isoformat().replace('+00:00', 'Z')
        
        alert_item = {
            'alert_id': alert_id,
            'user_phone': body['user_phone'],
            'crypto_symbol': body['crypto_symbol'].upper(),
            'target_price': target_price,
            'condition': body['condition'],
            'status': 'active',
            'created_at': timestamp,
            'updated_at': timestamp
        }
        
        # Save to DynamoDB
        table.put_item(Item=alert_item)
        
        # Convert Decimal to float for JSON response
        response_item = {k: float(v) if isinstance(v, Decimal) else v 
                        for k, v in alert_item.items()}
        
        return {
            'statusCode': 201,
            'headers': {
                'Content-Type': 'application/json',
                'Access-Control-Allow-Origin': '*'
            },
            'body': json.dumps(response_item)
        }
        
    except Exception as e:
        print(f"Error creating alert: {str(e)}")
        return {
            'statusCode': 500,
            'headers': {
                'Content-Type': 'application/json',
                'Access-Control-Allow-Origin': '*'
            },
            'body': json.dumps({
                'error': 'Internal server error',
                'message': str(e)
            })
        }
