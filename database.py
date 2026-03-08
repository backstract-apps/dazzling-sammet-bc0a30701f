

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-e9a38ca1381b4d978c82ec063a3d045b-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzI5ODgzMzQsInAiOnsicm9hIjp7Im5zIjpbIjAxOWNjZTU2LWU3MDEtNzk4YS04ZDJhLWU1YjVjZDM0ZDJmZCJdfSwicnciOnsibnMiOlsiMDE5Y2NlNTYtZTcwMS03OThhLThkMmEtZTViNWNkMzRkMmZkIl19fSwicmlkIjoiZDU1MjdkNTEtMWU3Ny00ZDM3LTlkNzgtY2ZmMDkwM2I5NWMwIn0.MBhjsHnkJaXTVzGZXIm8NFpBtIjUO30-k_BjZqmNUqKME9v0r4exQpTylTc71np54Dgk1ikoTQxdHSvTYjmbDQ",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

