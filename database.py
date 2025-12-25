

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-51b9119da32641f882945185c0cdd631-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NjY2NjU4OTksInAiOnsicm9hIjp7Im5zIjpbIjlmZGVmYTJiLTIxYzktNDk2Yy1hY2NiLTcxYmU3MWZlMTlhYiJdfSwicnciOnsibnMiOlsiOWZkZWZhMmItMjFjOS00OTZjLWFjY2ItNzFiZTcxZmUxOWFiIl19fSwicmlkIjoiMWQwODYxNDMtOTA5Ny00Yjg5LWE4M2UtYWM5MzdiZDE2NWM4In0.qAcWGuSvt4cztpOlBWPt5V_oFegWiDOtrfD91qqbz-_jh3AHKIz3fwJeiztPjBuXoBkObLeM6yqNJsi6YrTvAg",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

