# HubSpot Deals API Integration

## Endpoint
- Deals: `GET /crm/v3/objects/deals`

## Authentication
- Use **Private App Access Token** (Bearer token)
- Required scope: `crm.objects.deals.read`

## Query parameters
- `limit` - page size (default 100)
- `after` - cursor for pagination
- `properties` - comma separated property list

## Example request
GET https://api.hubapi.com/crm/v3/objects/deals?limit=100&properties=dealname,amount,dealstage
Authorization: Bearer <token>
