import os

import psycopg2
from dotenv import load_dotenv
from psycopg2.extras import LogicalReplicationConnection

load_dotenv()

pgdb_password = os.getenv("PGDB_PASSWORD")
pgdb_port = os.getenv("PGDB_PORT")

# Connect To Postgres
conn = psycopg2.connect(
    host="localhost",
    port=pgdb_port,
    dbname="postgres",
    user="postgres",
    password=pgdb_password,
    connection_factory=LogicalReplicationConnection,
)
cur = conn.cursor()


def consume(msg):
    print(msg.payload)
    msg.cursor.send_feedback(flush_lsn=msg.data_start)


cur.start_replication(slot_name="spike", decode=True)
cur.consume_stream(consume)
