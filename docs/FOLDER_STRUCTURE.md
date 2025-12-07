# Folder Structure

```
CryptoPriceAlerting/
├── docs/
│   ├── API_ROUTES.md           # API Gateway route definitions and examples
│   ├── DEPLOYMENT.md           # Deployment guide and instructions
│   └── DYNAMODB_SCHEMA.md      # DynamoDB table schema and design
│
├── lambda/
│   ├── api/                    # API Lambda functions
│   │   ├── create_alert.py     # POST /alerts - Create new alert
│   │   ├── get_alerts.py       # GET /alerts - Retrieve user alerts
│   │   ├── update_alert.py     # PUT /alerts/{id} - Update alert
│   │   └── delete_alert.py     # DELETE /alerts/{id} - Delete alert
│   │
│   └── scheduler/              # Scheduled Lambda functions
│       └── price_checker.py    # Checks prices and triggers alerts
│
├── template.yaml               # AWS SAM/CloudFormation template
├── requirements.txt            # Python dependencies
└── README.md                   # Project overview
```

## Directory Details

### `/docs`
Contains all documentation files:
- **API_ROUTES.md**: Complete API documentation with request/response examples
- **DEPLOYMENT.md**: Step-by-step deployment guide
- **DYNAMODB_SCHEMA.md**: Database schema, indexes, and data model
- **FOLDER_STRUCTURE.md**: This file

### `/lambda/api`
Contains Lambda functions that handle API Gateway requests:
- **create_alert.py**: Creates new price alerts with validation
- **get_alerts.py**: Retrieves alerts for a specific user
- **update_alert.py**: Updates existing alert parameters
- **delete_alert.py**: Removes alerts from the system

All API functions:
- Use boto3 for DynamoDB operations
- Return proper HTTP status codes
- Include CORS headers
- Validate input data
- Handle errors gracefully

### `/lambda/scheduler`
Contains scheduled Lambda functions:
- **price_checker.py**: 
  - Runs on a schedule (every 5 minutes by default)
  - Fetches current crypto prices from CoinGecko API
  - Compares prices against active alerts
  - Sends SMS via SNS when conditions are met
  - Updates alert status in DynamoDB

## File Purposes

### `template.yaml`
AWS SAM template that defines:
- DynamoDB table with indexes
- API Gateway with REST endpoints
- Lambda functions and their configurations
- IAM roles and permissions
- EventBridge schedule for price checker
- CloudWatch log groups

### `requirements.txt`
Python dependencies for Lambda functions:
- `boto3`: AWS SDK for Python

## Deployment Artifacts

When you run `sam build`, the following are created in `.aws-sam/`:
- Built Lambda function packages
- Compiled CloudFormation template
- Dependency layers

## Development Workflow

1. **Modify Lambda Functions**: Edit files in `lambda/api/` or `lambda/scheduler/`
2. **Update Infrastructure**: Edit `template.yaml`
3. **Build**: Run `sam build`
4. **Test Locally**: Run `sam local invoke` or `sam local start-api`
5. **Deploy**: Run `sam deploy`

## Adding New Functionality

### New API Endpoint
1. Create new Python file in `lambda/api/`
2. Implement `lambda_handler(event, context)` function
3. Add function definition in `template.yaml` under `Resources`
4. Add API event trigger with path and method
5. Run `sam build && sam deploy`

### New Scheduled Task
1. Create new Python file in `lambda/scheduler/`
2. Implement `lambda_handler(event, context)` function
3. Add function definition in `template.yaml`
4. Add Schedule event trigger
5. Run `sam build && sam deploy`

### New Documentation
1. Create new markdown file in `docs/`
2. Link from README.md if needed
3. Commit and push changes

## Best Practices

1. **Keep Lambda functions focused**: One function = one responsibility
2. **Use environment variables**: For configuration (table names, etc.)
3. **Implement proper error handling**: Try-except blocks with logging
4. **Validate input**: Check all required fields and formats
5. **Use CloudWatch logs**: Print statements for debugging
6. **Version control**: Commit changes incrementally
7. **Document changes**: Update relevant documentation files
