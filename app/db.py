import os
from pathlib import Path

from dotenv import load_dotenv
from sqlalchemy import create_engine, text, URL

ROOT_DIR = Path(__file__).resolve().parent.parent

load_dotenv(ROOT_DIR / ".env", override=False)


def get_engine():
    url = URL.create(
        drivername="postgresql+psycopg",
        username=os.getenv("DB_USER", "algo_app"),
        password=os.environ["DB_PASSWORD"],
        host=os.getenv("DB_HOST", "localhost"),
        port=int(os.getenv("DB_PORT", "5432")),
        database=os.getenv("DB_NAME", "algo_trading"),
    )

    return create_engine(
        url,
        pool_pre_ping=True,
        pool_size=5,
        max_overflow=5,
    )


if __name__ == "__main__":
    engine = get_engine()

    with engine.connect() as conn:
        result = conn.execute(text(
            "SELECT current_database(), current_user"
        )).one()

        print("Database connection successful")
        print("Database:", result[0])
        print("User:", result[1])

    engine.dispose()