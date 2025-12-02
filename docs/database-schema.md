# Database schema

## deals
- id TEXT PRIMARY KEY
- dealname TEXT
- amount NUMERIC
- dealstage TEXT
- closedate TIMESTAMP
- _extracted_at TIMESTAMP

## checkpoints
- id SERIAL
- cursor TEXT
- created_at TIMESTAMP
