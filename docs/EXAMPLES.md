# Example Usage

This document provides practical examples of using the Crypto Price Alerting Service.

## API Examples

### Create a BTC Alert (Notify when above $50,000)

```bash
curl -X POST https://your-api-url.execute-api.us-east-1.amazonaws.com/prod/alerts \
  -H "Content-Type: application/json" \
  -d '{
    "user_phone": "+1234567890",
    "crypto_symbol": "BTC",
    "target_price": 50000,
    "condition": "above"
  }'
```

**Response:**
```json
{
  "alert_id": "123e4567-e89b-12d3-a456-426614174000",
  "user_phone": "+1234567890",
  "crypto_symbol": "BTC",
  "target_price": 50000.0,
  "condition": "above",
  "status": "active",
  "created_at": "2025-12-02T22:00:00.000Z",
  "updated_at": "2025-12-02T22:00:00.000Z"
}
```

### Create an ETH Alert (Notify when below $2,000)

```bash
curl -X POST https://your-api-url.execute-api.us-east-1.amazonaws.com/prod/alerts \
  -H "Content-Type: application/json" \
  -d '{
    "user_phone": "+1234567890",
    "crypto_symbol": "ETH",
    "target_price": 2000,
    "condition": "below"
  }'
```

### Get All Your Alerts

```bash
curl "https://your-api-url.execute-api.us-east-1.amazonaws.com/prod/alerts?user_phone=%2B1234567890"
```

**Note:** URL encode the `+` in the phone number as `%2B`

**Response:**
```json
{
  "alerts": [
    {
      "alert_id": "123e4567-e89b-12d3-a456-426614174000",
      "user_phone": "+1234567890",
      "crypto_symbol": "BTC",
      "target_price": 50000.0,
      "condition": "above",
      "status": "active",
      "created_at": "2025-12-02T22:00:00.000Z",
      "updated_at": "2025-12-02T22:00:00.000Z"
    },
    {
      "alert_id": "223e4567-e89b-12d3-a456-426614174001",
      "user_phone": "+1234567890",
      "crypto_symbol": "ETH",
      "target_price": 2000.0,
      "condition": "below",
      "status": "active",
      "created_at": "2025-12-02T22:05:00.000Z",
      "updated_at": "2025-12-02T22:05:00.000Z"
    }
  ]
}
```

### Update an Alert

Change the target price and condition:

```bash
curl -X PUT https://your-api-url.execute-api.us-east-1.amazonaws.com/prod/alerts/123e4567-e89b-12d3-a456-426614174000 \
  -H "Content-Type: application/json" \
  -d '{
    "target_price": 55000,
    "condition": "below"
  }'
```

Deactivate an alert:

```bash
curl -X PUT https://your-api-url.execute-api.us-east-1.amazonaws.com/prod/alerts/123e4567-e89b-12d3-a456-426614174000 \
  -H "Content-Type: application/json" \
  -d '{
    "status": "inactive"
  }'
```

### Delete an Alert

```bash
curl -X DELETE https://your-api-url.execute-api.us-east-1.amazonaws.com/prod/alerts/123e4567-e89b-12d3-a456-426614174000
```

**Response:**
```json
{
  "message": "Alert deleted successfully",
  "alert_id": "123e4567-e89b-12d3-a456-426614174000"
}
```

## Python Example

```python
import requests
import json

API_URL = "https://your-api-url.execute-api.us-east-1.amazonaws.com/prod"
PHONE_NUMBER = "+1234567890"

def create_alert(crypto, target_price, condition):
    """Create a new price alert"""
    response = requests.post(
        f"{API_URL}/alerts",
        json={
            "user_phone": PHONE_NUMBER,
            "crypto_symbol": crypto,
            "target_price": target_price,
            "condition": condition
        }
    )
    return response.json()

def get_alerts():
    """Get all alerts for a user"""
    response = requests.get(
        f"{API_URL}/alerts",
        params={"user_phone": PHONE_NUMBER}
    )
    return response.json()

def update_alert(alert_id, **kwargs):
    """Update an existing alert"""
    response = requests.put(
        f"{API_URL}/alerts/{alert_id}",
        json=kwargs
    )
    return response.json()

def delete_alert(alert_id):
    """Delete an alert"""
    response = requests.delete(f"{API_URL}/alerts/{alert_id}")
    return response.json()

# Example usage
if __name__ == "__main__":
    # Create alert for BTC
    btc_alert = create_alert("BTC", 50000, "above")
    print(f"Created alert: {btc_alert}")
    
    # Get all alerts
    alerts = get_alerts()
    print(f"All alerts: {alerts}")
    
    # Update alert
    if alerts['alerts']:
        alert_id = alerts['alerts'][0]['alert_id']
        updated = update_alert(alert_id, target_price=55000)
        print(f"Updated alert: {updated}")
```

## JavaScript/Node.js Example

```javascript
const axios = require('axios');

const API_URL = 'https://your-api-url.execute-api.us-east-1.amazonaws.com/prod';
const PHONE_NUMBER = '+1234567890';

// Create a new alert
async function createAlert(crypto, targetPrice, condition) {
    const response = await axios.post(`${API_URL}/alerts`, {
        user_phone: PHONE_NUMBER,
        crypto_symbol: crypto,
        target_price: targetPrice,
        condition: condition
    });
    return response.data;
}

// Get all alerts
async function getAlerts() {
    const response = await axios.get(`${API_URL}/alerts`, {
        params: { user_phone: PHONE_NUMBER }
    });
    return response.data;
}

// Update an alert
async function updateAlert(alertId, updates) {
    const response = await axios.put(`${API_URL}/alerts/${alertId}`, updates);
    return response.data;
}

// Delete an alert
async function deleteAlert(alertId) {
    const response = await axios.delete(`${API_URL}/alerts/${alertId}`);
    return response.data;
}

// Example usage
(async () => {
    try {
        // Create BTC alert
        const btcAlert = await createAlert('BTC', 50000, 'above');
        console.log('Created alert:', btcAlert);
        
        // Create ETH alert
        const ethAlert = await createAlert('ETH', 2000, 'below');
        console.log('Created alert:', ethAlert);
        
        // Get all alerts
        const alerts = await getAlerts();
        console.log('All alerts:', alerts);
        
        // Update first alert
        if (alerts.alerts.length > 0) {
            const alertId = alerts.alerts[0].alert_id;
            const updated = await updateAlert(alertId, { target_price: 55000 });
            console.log('Updated alert:', updated);
        }
    } catch (error) {
        console.error('Error:', error.response?.data || error.message);
    }
})();
```

## Common Use Cases

### 1. Buy Low Alert
Get notified when your favorite crypto drops to your target buy price:

```bash
curl -X POST https://your-api-url/prod/alerts \
  -H "Content-Type: application/json" \
  -d '{
    "user_phone": "+1234567890",
    "crypto_symbol": "BTC",
    "target_price": 30000,
    "condition": "below"
  }'
```

### 2. Sell High Alert
Get notified when crypto reaches your profit target:

```bash
curl -X POST https://your-api-url/prod/alerts \
  -H "Content-Type: application/json" \
  -d '{
    "user_phone": "+1234567890",
    "crypto_symbol": "ETH",
    "target_price": 5000,
    "condition": "above"
  }'
```

### 3. Multiple Alerts for Same Crypto
Create multiple price targets (e.g., different resistance levels):

```bash
# Alert 1: BTC above $50k
curl -X POST https://your-api-url/prod/alerts \
  -H "Content-Type: application/json" \
  -d '{"user_phone": "+1234567890", "crypto_symbol": "BTC", "target_price": 50000, "condition": "above"}'

# Alert 2: BTC above $60k
curl -X POST https://your-api-url/prod/alerts \
  -H "Content-Type: application/json" \
  -d '{"user_phone": "+1234567890", "crypto_symbol": "BTC", "target_price": 60000, "condition": "above"}'

# Alert 3: BTC below $40k
curl -X POST https://your-api-url/prod/alerts \
  -H "Content-Type: application/json" \
  -d '{"user_phone": "+1234567890", "crypto_symbol": "BTC", "target_price": 40000, "condition": "below"}'
```

## SMS Notification Example

When an alert triggers, you'll receive an SMS like:

```
Crypto Alert: BTC has reached $50123.45! Your target was $50000.00 (above).
```

## Testing Without SMS

To test the service without sending actual SMS messages:

1. Check CloudWatch logs for the PriceChecker function
2. Create alerts with realistic prices
3. Wait for the scheduled check (runs every 5 minutes)
4. Review logs to see if alerts would trigger

```bash
# View logs
sam logs -n PriceCheckerFunction --tail

# Or use AWS CLI
aws logs tail /aws/lambda/prod-PriceChecker --follow
```

## Error Handling Examples

### Invalid Phone Number

```bash
curl -X POST https://your-api-url/prod/alerts \
  -H "Content-Type: application/json" \
  -d '{
    "user_phone": "1234567890",
    "crypto_symbol": "BTC",
    "target_price": 50000,
    "condition": "above"
  }'
```

**Response:**
```json
{
  "error": "Invalid request",
  "message": "user_phone must be in E.164 format (e.g., +1234567890)"
}
```

### Invalid Condition

```bash
curl -X POST https://your-api-url/prod/alerts \
  -H "Content-Type: application/json" \
  -d '{
    "user_phone": "+1234567890",
    "crypto_symbol": "BTC",
    "target_price": 50000,
    "condition": "equals"
  }'
```

**Response:**
```json
{
  "error": "Invalid request",
  "message": "condition must be either \"above\" or \"below\""
}
```

### Alert Not Found

```bash
curl -X DELETE https://your-api-url/prod/alerts/invalid-id
```

**Response:**
```json
{
  "error": "Alert not found",
  "message": "Alert with id invalid-id does not exist"
}
```
