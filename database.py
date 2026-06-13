

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-18c2ba6b689c4c90ab6ceca520814b4a-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3ODEzMjE2NDEsInAiOnsicm9hIjp7Im5zIjpbIjAxOWViZjBiLTI1MDEtNzgwOS1hZmUxLWNlNWY1NzYxNzlhYiJdfSwicnciOnsibnMiOlsiMDE5ZWJmMGItMjUwMS03ODA5LWFmZTEtY2U1ZjU3NjE3OWFiIl19fSwicmlkIjoiZTA0NzY1NGUtN2EzYi00YWU5LTg4ZDQtM2IyNmI1MThlZTUzIn0.e1Jy_W27MxNXZulqdt8-ALLAexIktixs7h3FN3eQ4GVgmyn8_AHXS71NR6AoM2HR7ecgc-f0KH7UPfO48ZAFDA",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

