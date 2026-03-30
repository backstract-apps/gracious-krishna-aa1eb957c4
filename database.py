

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-974993b529cc4e6eb8d0e30c31c25be7-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzQ4NTEzMDIsInAiOnsicm9hIjp7Im5zIjpbIjAxOWQzZDYxLThkMDEtNzY5NS1hMmJkLTM1YjQ5ZGRlYzg1MyJdfSwicnciOnsibnMiOlsiMDE5ZDNkNjEtOGQwMS03Njk1LWEyYmQtMzViNDlkZGVjODUzIl19fSwicmlkIjoiYjZkNGYwYTUtMzAxZi00M2FmLWE0YzQtOGNmMjBjZjhlYmE1In0.gYvgJ9Eh6kyIYGfovVnZA3hPmwjWtSwTs_sUNifJUJ-OXPHCF0XEb9mirRjKt4C9ruHUwpOfroQrxQjQmgimBw",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

