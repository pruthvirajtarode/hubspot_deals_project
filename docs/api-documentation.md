# Service API Documentation

## Health
`GET /health`  
Returns 200 when service is healthy.

## Start Scan
`POST /start-scan`  
Headers: Authorization: Bearer <token>  
Body: optional JSON with parameters

Response:
{
  "status":"completed",
  "result": { "extracted": 5 }
}
