"""
Lambda function to delete a crypto price alert.
"""
import json
import boto3
import os

dynamodb = boto3.resource('dynamodb')
table_name = os.environ.get('ALERTS_TABLE', 'CryptoAlerts')
table = dynamodb.Table(table_name)


def lambda_handler(event, context):
    """
    Delete an alert from DynamoDB.
    
    Expected path parameter:
    - alert_id: UUID of the alert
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
        
        # Delete the alert
        table.delete_item(Key={'alert_id': alert_id})
        
        return {
            'statusCode': 200,
            'headers': {
                'Content-Type': 'application/json',
                'Access-Control-Allow-Origin': '*'
            },
            'body': json.dumps({
                'message': 'Alert deleted successfully',
                'alert_id': alert_id
            })
        }
        
    except Exception as e:
        print(f"Error deleting alert: {str(e)}")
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
