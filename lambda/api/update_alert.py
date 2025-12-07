"""
Lambda function to update an existing crypto price alert.
"""
import json
import boto3
import os
from datetime import datetime, timezone
from decimal import Decimal
from boto3.dynamodb.conditions import Key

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
    Update an existing alert in DynamoDB.
    
    Expected path parameter:
    - alert_id: UUID of the alert
    
    Expected event body (all fields optional):
    {
        "target_price": 55000,
        "condition": "below",
        "status": "active"
    }
    """
    try:
        # Get alert_id from path parameters
        path_params = event.get('pathParameters', {})
        alert_id = path_params.get('alert_id')
        
        if not alert_id:
            return {
                'statusCode': 400,
                'headers': {
                    'Content-Type': 'application/json',
                    'Access-Control-Allow-Origin': '*'
                },
                'body': json.dumps({
                    'error': 'Invalid request',
                    'message': 'Missing path parameter: alert_id'
                })
            }
        
        # Parse request body
        body = json.loads(event.get('body', '{}'))
        
        if not body:
            return {
                'statusCode': 400,
                'headers': {
                    'Content-Type': 'application/json',
                    'Access-Control-Allow-Origin': '*'
                },
                'body': json.dumps({
                    'error': 'Invalid request',
                    'message': 'Request body is empty'
                })
            }
        
        # Check if alert exists
        response = table.get_item(Key={'alert_id': alert_id})
        if 'Item' not in response:
            return {
                'statusCode': 404,
                'headers': {
                    'Content-Type': 'application/json',
                    'Access-Control-Allow-Origin': '*'
                },
                'body': json.dumps({
                    'error': 'Alert not found',
                    'message': f'Alert with id {alert_id} does not exist'
                })
            }
        
        # Build update expression
        update_expression = "SET updated_at = :updated_at"
        expression_values = {
            ':updated_at': datetime.now(timezone.utc).isoformat().replace('+00:00', 'Z')
        }
        
        # Add optional fields to update
        if 'target_price' in body:
            try:
                target_price = Decimal(str(body['target_price']))
                if target_price <= 0:
                    raise ValueError("Price must be positive")
                update_expression += ", target_price = :target_price"
                expression_values[':target_price'] = target_price
            except (ValueError, TypeError):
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
        
        if 'condition' in body:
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
            update_expression += ", condition = :condition"
            expression_values[':condition'] = body['condition']
        
        if 'status' in body:
            if body['status'] not in ['active', 'triggered', 'inactive']:
                return {
                    'statusCode': 400,
                    'headers': {
                        'Content-Type': 'application/json',
                        'Access-Control-Allow-Origin': '*'
                    },
                    'body': json.dumps({
                        'error': 'Invalid request',
                        'message': 'status must be "active", "triggered", or "inactive"'
                    })
                }
            update_expression += ", #status = :status"
            expression_values[':status'] = body['status']
        
        # Update the item
        update_params = {
            'Key': {'alert_id': alert_id},
            'UpdateExpression': update_expression,
            'ExpressionAttributeValues': expression_values,
            'ReturnValues': 'ALL_NEW'
        }
        
        # Add ExpressionAttributeNames if status is being updated
        if 'status' in body:
            update_params['ExpressionAttributeNames'] = {'#status': 'status'}
        
        response = table.update_item(**update_params)
        
        updated_item = response['Attributes']
        
        return {
            'statusCode': 200,
            'headers': {
                'Content-Type': 'application/json',
                'Access-Control-Allow-Origin': '*'
            },
            'body': json.dumps(updated_item, default=decimal_default)
        }
        
    except Exception as e:
        print(f"Error updating alert: {str(e)}")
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
