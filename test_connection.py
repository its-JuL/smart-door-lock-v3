from sqlalchemy import text

from app.core.database import engine

try:
    with engine.connect() as conn:
        conn.execute(text("SELECT 1"))
        print("✅ Database Connected")
except Exception as e:
    print(e)