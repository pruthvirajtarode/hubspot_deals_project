import psycopg2
import os

class Database:
    def __init__(self):
        self.host = os.getenv("POSTGRES_HOST")
        self.port = int(os.getenv("POSTGRES_PORT"))
        self.db = os.getenv("POSTGRES_DB")
        self.user = os.getenv("POSTGRES_USER")
        self.password = os.getenv("POSTGRES_PASSWORD")

        self._conn = None
        self._ensure_schema()

    def _connect(self):
        if not self._conn:
            self._conn = psycopg2.connect(
                host=self.host,
                port=self.port,
                dbname=self.db,
                user=self.user,
                password=self.password
            )
        return self._conn

    def _ensure_schema(self):
        conn = self._connect()
        cur = conn.cursor()

        cur.execute("""
        CREATE TABLE IF NOT EXISTS deals (
            id TEXT PRIMARY KEY,
            dealname TEXT,
            amount NUMERIC,
            dealstage TEXT,
            closedate TEXT,
            _extracted_at TIMESTAMP DEFAULT NOW()
        );
        """)

        cur.execute("""
        CREATE TABLE IF NOT EXISTS checkpoints (
            id SERIAL PRIMARY KEY,
            cursor TEXT,
            created_at TIMESTAMP DEFAULT NOW()
        );
        """)

        conn.commit()
        cur.close()

    def insert_deal(self, record):
        conn = self._connect()
        cur = conn.cursor()

        cur.execute("""
            INSERT INTO deals (id, dealname, amount, dealstage, closedate)
            VALUES (%s,%s,%s,%s,%s)
            ON CONFLICT (id) DO UPDATE 
            SET dealname=EXCLUDED.dealname,
                amount=EXCLUDED.amount,
                dealstage=EXCLUDED.dealstage,
                closedate=EXCLUDED.closedate;
        """, (
            record["id"],
            record["dealname"],
            record["amount"],
            record["dealstage"],
            record["closedate"]
        ))

        conn.commit()
        cur.close()

    def fetch_deals(self):
        conn = self._connect()
        cur = conn.cursor()

        cur.execute("SELECT id, dealname, amount, dealstage FROM deals ORDER BY _extracted_at DESC;")
        rows = cur.fetchall()
        cur.close()

        return [
            {"id": r[0], "name": r[1], "amount": r[2], "stage": r[3]}
            for r in rows
        ]

    def save_checkpoint(self, cursor):
        if cursor:
            conn = self._connect()
            cur = conn.cursor()
            cur.execute("INSERT INTO checkpoints (cursor) VALUES (%s)", (cursor,))
            conn.commit()
            cur.close()
