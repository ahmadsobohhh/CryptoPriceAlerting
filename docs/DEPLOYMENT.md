# Deployment Guide

This guide walks you through deploying the Crypto Price Alerting Service to AWS.

## Prerequisites

1. **AWS Account** with appropriate permissions
2. **AWS CLI** installed and configured
3. **AWS SAM CLI** installed ([Installation Guide](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/serverless-sam-cli-install.html))
4. **Python 3.11** or later
5. **AWS SNS SMS permissions** enabled for your account

## AWS SNS SMS Setup

Before deploying, ensure SMS messaging is enabled in your AWS account:

1. Go to AWS SNS Console
2. Navigate to "Text messaging (SMS)" in the left menu
3. Set up your SMS spending limit
4. Configure SMS preferences (optional)
5. If needed, request production access for SMS in the SNS Sandbox

**Note:** SMS messages from SNS may require verification in sandbox mode. For production use, request to move out of the sandbox.

## Deployment Steps

### 1. Clone the Repository

```bash
git clone https://github.com/ahmadsobohhh/CryptoPriceAlerting.git
cd CryptoPriceAlerting
```

### 2. Build the Application

```bash
sam build
```

This command:
- Downloads dependencies specified in `requirements.txt`
- Prepares Lambda function packages
- Validates the SAM template

### 3. Deploy to AWS

For first-time deployment:

```bash
sam deploy --guided
```

You'll be prompted for:
- **Stack Name**: e.g., `crypto-alert-service`
- **AWS Region**: e.g., `us-east-1`
- **Environment**: e.g., `prod` or `dev`
- **Confirm changes before deploy**: `Y`
- **Allow SAM CLI IAM role creation**: `Y`
- **Save arguments to configuration file**: `Y`

For subsequent deployments:

```bash
sam deploy
```

### 4. Get API Endpoint

After successful deployment, the API Gateway URL will be displayed in the outputs:

```
CloudFormation outputs from deployed stack
-------------------------------------------------------------------
Outputs
-------------------------------------------------------------------
Key                 ApiUrl
Description         API Gateway endpoint URL
Value               https://xxxxxxxxxx.execute-api.us-east-1.amazonaws.com/prod
-------------------------------------------------------------------
```

Save this URL for making API requests.

## Configuration

### Environment Variables

The Lambda functions use the following environment variables (automatically configured):

- `ALERTS_TABLE`: DynamoDB table name

### Scheduler Configuration

The price checker runs every 5 minutes by default. To change the frequency:

1. Edit `template.yaml`
2. Find `PriceCheckerFunction` → `Events` → `ScheduledEvent` → `Schedule`
3. Modify the rate (e.g., `rate(10 minutes)`, `rate(1 hour)`)
4. Redeploy with `sam deploy`

## Testing the Deployment

### 1. Create an Alert

```bash
curl -X POST https://your-api-url/prod/alerts \
  -H "Content-Type: application/json" \
  -d '{
    "user_phone": "+1234567890",
    "crypto_symbol": "BTC",
    "target_price": 50000,
    "condition": "above"
  }'
```

### 2. Get Alerts

```bash
curl "https://your-api-url/prod/alerts?user_phone=+1234567890"
```

### 3. Update an Alert

```bash
curl -X PUT https://your-api-url/prod/alerts/{alert_id} \
  -H "Content-Type: application/json" \
  -d '{
    "target_price": 55000,
    "condition": "below"
  }'
```

### 4. Delete an Alert

```bash
curl -X DELETE https://your-api-url/prod/alerts/{alert_id}
```

## Monitoring

### CloudWatch Logs

View Lambda function logs in CloudWatch:

```bash
sam logs -n CreateAlertFunction --tail
sam logs -n PriceCheckerFunction --tail
```

### DynamoDB

Monitor table metrics in the AWS Console:
- Go to DynamoDB → Tables → `prod-CryptoAlerts`
- Check the "Metrics" tab for read/write activity

### SNS

Monitor SMS delivery in the AWS Console:
- Go to SNS → Text messaging (SMS)
- Check delivery logs and metrics

## Cost Considerations

### Estimated Monthly Costs (Low Volume)

- **API Gateway**: ~$3.50 per million requests
- **Lambda**: Free tier includes 1M requests/month and 400,000 GB-seconds compute
- **DynamoDB**: Pay-per-request pricing, ~$1.25 per million writes
- **SNS SMS**: ~$0.00645 per SMS in US (varies by country)
- **CloudWatch Logs**: ~$0.50 per GB ingested

**Example for 100 users:**
- 500 alerts created/month: negligible
- Price checker runs 8,640 times/month: negligible (within free tier)
- 50 SMS notifications/month: ~$0.32
- **Total: ~$1-2/month** (excluding SMS, which varies by usage)

## Cleanup

To delete all resources:

```bash
sam delete
```

Or delete the CloudFormation stack from the AWS Console.

## Troubleshooting

### SMS Not Sending

1. Check SNS permissions in IAM
2. Verify phone number format (E.164: +1234567890)
3. Check if your account is in SNS sandbox mode
4. Review CloudWatch logs for SNS errors

### Price Checker Not Running

1. Check EventBridge rule is enabled
2. Review CloudWatch logs for errors
3. Verify Lambda execution role has DynamoDB and SNS permissions

### API Errors

1. Check API Gateway logs in CloudWatch
2. Verify DynamoDB table exists
3. Check Lambda function permissions
4. Review request/response format

## Security Recommendations

1. **Enable API Gateway Authentication**
   - Use API Keys, IAM, or Cognito
   - Add rate limiting

2. **Encrypt Sensitive Data**
   - Enable DynamoDB encryption at rest (enabled by default)
   - Use AWS KMS for additional encryption

3. **Monitor Usage**
   - Set up CloudWatch alarms for unusual activity
   - Monitor SMS spending limits

4. **Use Least Privilege IAM Policies**
   - Review and restrict Lambda execution roles
   - Limit SNS publish permissions to specific topics/numbers

## Next Steps

1. Add API authentication (API Keys or Cognito)
2. Implement user management
3. Add support for more cryptocurrencies
4. Create a web frontend
5. Add email notifications as an alternative to SMS
6. Implement alert history and analytics
