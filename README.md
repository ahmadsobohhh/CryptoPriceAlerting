# CryptoPriceAlerting

A lightweight serverless tool that lets users set custom price alerts for popular cryptocurrencies. The service checks prices on a schedule and sends an SMS notification whenever a user's target is reached. Built using AWS Lambda, API Gateway, DynamoDB, and SNS for a fully managed, zero-maintenance workflow.

## Features

- 🚀 **Serverless Architecture** - No servers to manage, scales automatically
- 💰 **Cost-Effective** - Pay only for what you use, ~$1-2/month for low volume
- 📱 **SMS Notifications** - Get instant alerts via AWS SNS
- 🔄 **Automated Price Checking** - Scheduled checks every 5 minutes
- 🌐 **RESTful API** - Easy-to-use CRUD operations for alerts
- 🔒 **Secure** - Built on AWS infrastructure with IAM permissions
- 📊 **20+ Cryptocurrencies Supported** - BTC, ETH, DOGE, SOL, and more

## Architecture

```
┌─────────────┐         ┌──────────────┐         ┌─────────────┐
│   Client    │────────>│ API Gateway  │────────>│   Lambda    │
│ (User/App)  │         │   (REST)     │         │  Functions  │
└─────────────┘         └──────────────┘         └──────┬──────┘
                                                         │
                                                         ▼
                        ┌──────────────┐         ┌─────────────┐
                        │  EventBridge │────────>│Price Checker│
                        │  (Schedule)  │         │   Lambda    │
                        └──────────────┘         └──────┬──────┘
                                                         │
                        ┌──────────────┐                │
                        │   DynamoDB   │<───────────────┘
                        │ (Alerts DB)  │                │
                        └──────────────┘                │
                                                         │
                        ┌──────────────┐                │
                        │   AWS SNS    │<───────────────┘
                        │  (SMS/Text)  │
                        └──────────────┘
```

## Quick Start

### Prerequisites

- AWS Account with CLI configured
- AWS SAM CLI installed
- Python 3.11+

### Deploy

```bash
# Clone repository
git clone https://github.com/ahmadsobohhh/CryptoPriceAlerting.git
cd CryptoPriceAlerting

# Build and deploy
sam build
sam deploy --guided
```

See [Deployment Guide](docs/DEPLOYMENT.md) for detailed instructions.

### Usage

**Create an Alert:**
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

**Get Your Alerts:**
```bash
curl "https://your-api-url/prod/alerts?user_phone=+1234567890"
```

## Supported Cryptocurrencies

BTC, ETH, USDT, BNB, SOL, XRP, USDC, ADA, DOGE, AVAX, SHIB, DOT, MATIC, LTC, UNI, LINK, ATOM, XLM, ALGO, VET

## Documentation

- [API Routes](docs/API_ROUTES.md) - Complete API documentation
- [DynamoDB Schema](docs/DYNAMODB_SCHEMA.md) - Database design
- [Deployment Guide](docs/DEPLOYMENT.md) - Step-by-step deployment
- [Folder Structure](docs/FOLDER_STRUCTURE.md) - Project organization

## Project Structure

```
CryptoPriceAlerting/
├── docs/                  # Documentation
├── lambda/
│   ├── api/              # CRUD API Lambda functions
│   └── scheduler/        # Price checking Lambda
├── template.yaml         # SAM/CloudFormation template
├── requirements.txt      # Python dependencies
└── README.md
```

## How It Works

1. **User creates an alert** via API (e.g., notify when BTC > $50,000)
2. **Alert stored in DynamoDB** with status "active"
3. **Price checker runs every 5 minutes** (scheduled Lambda)
4. **Fetches current prices** from CoinGecko API (free, public)
5. **Compares prices** to active alert conditions
6. **Sends SMS via SNS** when target price is reached
7. **Updates alert status** to "triggered"

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/alerts` | Create new alert |
| GET | `/alerts?user_phone={phone}` | Get user's alerts |
| PUT | `/alerts/{id}` | Update alert |
| DELETE | `/alerts/{id}` | Delete alert |

See [API Routes](docs/API_ROUTES.md) for detailed documentation.

## Cost Estimate

For 100 users with moderate usage:
- API calls: ~$0.50/month
- Lambda executions: Free tier
- DynamoDB: ~$1/month
- SNS SMS: ~$0.32/month (50 messages)

**Total: ~$1-2/month** (excluding SMS, which varies)

## Security

- DynamoDB encryption at rest (enabled by default)
- IAM role-based permissions for Lambda functions
- API Gateway can be secured with API Keys, IAM, or Cognito
- CloudWatch logging for monitoring and debugging

## Contributing

Contributions welcome! Please feel free to submit a Pull Request.

## License

MIT License - See LICENSE file for details

## Support

For issues or questions:
- Open an issue on GitHub
- Check the [Deployment Guide](docs/DEPLOYMENT.md) for troubleshooting

## Acknowledgments

- Built with [AWS SAM](https://aws.amazon.com/serverless/sam/)
- Crypto prices from [CoinGecko API](https://www.coingecko.com/en/api)
- SMS notifications via [AWS SNS](https://aws.amazon.com/sns/)
