from sqlalchemy import create_engine, text
from config import DATABASE_URL

def check_badges_schema():
    engine = create_engine(DATABASE_URL)
    with engine.connect() as conn:
        result = conn.execute(text("SELECT column_name FROM information_schema.columns WHERE table_name = 'badges' ORDER BY ordinal_position"))
        columns = [row[0] for row in result]
        print(f"Badges table columns: {columns}")

if __name__ == "__main__":
    check_badges_schema()