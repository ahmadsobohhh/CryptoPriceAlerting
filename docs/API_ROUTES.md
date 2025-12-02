# API Gateway Routes

Base URL: `https://your-api-id.execute-api.region.amazonaws.com/prod`

## Endpoints

### 1. Create Alert
**POST** `/alerts`

**Request Body:**
```json
{
  "user_phone": "+1234567890",
  "crypto_symbol": "BTC",
  "target_price": 50000,
  "condition": "above"
}
```

**Response (201 Created):**
```json
{
  "alert_id": "123e4567-e89b-12d3-a456-426614174000",
  "user_phone": "+1234567890",
  "crypto_symbol": "BTC",
  "target_price": 50000,
  "condition": "above",
  "status": "active",
  "created_at": "2025-12-02T22:00:00.000Z",
  "updated_at": "2025-12-02T22:00:00.000Z"
}
```

### 2. Get Alerts
**GET** `/alerts?user_phone={phone}`

**Query Parameters:**
- `user_phone` (required): Phone number in E.164 format

**Response (200 OK):**
```json
{
  "alerts": [
    {
      "alert_id": "123e4567-e89b-12d3-a456-426614174000",
      "user_phone": "+1234567890",
      "crypto_symbol": "BTC",
      "target_price": 50000,
      "condition": "above",
      "status": "active",
      "created_at": "2025-12-02T22:00:00.000Z",
      "updated_at": "2025-12-02T22:00:00.000Z"
    }
  ]
}
```

### 3. Update Alert
**PUT** `/alerts/{alert_id}`

**Request Body:**
```json
{
  "target_price": 55000,
  "condition": "below",
  "status": "active"
}
```

**Response (200 OK):**
```json
{
  "alert_id": "123e4567-e89b-12d3-a456-426614174000",
  "user_phone": "+1234567890",
  "crypto_symbol": "BTC",
  "target_price": 55000,
  "condition": "below",
  "status": "active",
  "created_at": "2025-12-02T22:00:00.000Z",
  "updated_at": "2025-12-02T22:05:00.000Z"
}
```

### 4. Delete Alert
**DELETE** `/alerts/{alert_id}`

**Response (200 OK):**
```json
{
  "message": "Alert deleted successfully",
  "alert_id": "123e4567-e89b-12d3-a456-426614174000"
}
```

## Error Responses

### 400 Bad Request
```json
{
  "error": "Invalid request",
  "message": "Missing required field: user_phone"
}
```

### 404 Not Found
```json
{
  "error": "Alert not found",
  "message": "Alert with id 123e4567-e89b-12d3-a456-426614174000 does not exist"
}
```

### 500 Internal Server Error
```json
{
  "error": "Internal server error",
  "message": "An unexpected error occurred"
}
```

## Authentication

The API can be secured using:
- API Keys (configured in API Gateway)
- AWS IAM authorization
- Cognito User Pools
- Lambda Authorizers

For this implementation, API Keys are recommended for simplicity.
