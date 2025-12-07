"""
Lambda function to get alerts for a user.
"""
import json
import boto3
import os
from decimal import Decimal

dynamodb = boto3.resource('dynamodb')
table_name = os.environ.get('ALERTS_TABLE', 'CryptoAlerts')
table = dynamodb.Table(table_name)


def decimal_default(obj):
    """Helper function to convert Decimal to float for JSON serialization."""
    if isinstance(obj, Decimal):
        return float(obj)
    raise TypeError


def lambda_handler(event, context):
    """
    Get all alerts for a specific user.
    
    Expected query parameter:
    - user_phone: Phone number in E.164 format
    """
    try:
        # Get query parameters
        query_params = event.get('queryStringParameters', {})
        if not query_params:
            return {
                'statusCode': 400,
                'headers': {
                    'Content-Type': 'application/json',
                    'Access-Control-Allow-Origin': '*'
                },
                'body': json.dumps({
                    'error': 'Invalid request',
                    'message': 'Missing query parameter: user_phone'
                })
            }
        
        user_phone = query_params.get('user_phone')
        if not user_phone:
            return {
                'statusCode': 400,
                'headers': {
                    'Content-Type': 'application/json',
                    'Access-Control-Allow-Origin': '*'
                },
                'body': json.dumps({
                    'error': 'Invalid request',
                    'message': 'Missing query parameter: user_phone'
                })
            }
        
        # Query DynamoDB using GSI
        response = table.query(
            IndexName='UserPhoneIndex',
            KeyConditionExpression='user_phone = :phone',
            ExpressionAttributeValues={
                ':phone': user_phone
            }
        )
        
        alerts = response.get('Items', [])
        
        return {
            'statusCode': 200,
            'headers': {
                'Content-Type': 'application/json',
                'Access-Control-Allow-Origin': '*'
            },
            'body': json.dumps({
                'alerts': alerts
            }, default=decimal_default)
        }
        
    except Exception as e:
        print(f"Error getting alerts: {str(e)}")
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
