# DynamoDB Schema

## Alerts Table

**Table Name:** `CryptoAlerts`

**Primary Key:**
- Partition Key: `alert_id` (String) - Unique identifier for each alert

**Attributes:**
- `alert_id` (String) - UUID for the alert
- `user_phone` (String) - Phone number in E.164 format (e.g., +1234567890)
- `crypto_symbol` (String) - Cryptocurrency symbol (e.g., BTC, ETH, DOGE)
- `target_price` (Number) - Target price in USD
- `condition` (String) - Alert condition: "above" or "below"
- `status` (String) - Alert status: "active", "triggered", or "inactive"
- `created_at` (String) - ISO 8601 timestamp
- `updated_at` (String) - ISO 8601 timestamp
- `triggered_at` (String) - ISO 8601 timestamp when alert was triggered (optional)

**Global Secondary Indexes:**
- `UserPhoneIndex` - Partition key: `user_phone`, Sort key: `created_at`
  - Allows querying all alerts for a specific user
- `StatusIndex` - Partition key: `status`, Sort key: `crypto_symbol`
  - Allows querying active alerts efficiently

**Sample Item:**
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

## Capacity Settings

**Recommended Settings:**
- Billing Mode: Pay-per-request (On-Demand)
- Alternative: Provisioned with Auto Scaling
  - Read Capacity Units (RCU): 5 minimum, 100 maximum
  - Write Capacity Units (WCU): 5 minimum, 100 maximum
