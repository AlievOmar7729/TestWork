import asyncio
import asyncpg

from app.config.settings import DATABASE_URL


class DatabaseConnection:

    @staticmethod
    async def connect():

        for _ in range(10):
            try:
                return await asyncpg.connect(DATABASE_URL)
            except OSError:
                print("Waiting for PostgreSQL...")
                await asyncio.sleep(2)

        raise Exception("PostgreSQL is unavailable.")