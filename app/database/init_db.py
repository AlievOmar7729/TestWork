from app.database.connection import DatabaseConnection


class DatabaseInitializer:

    async def create_tables(self):

        conn = await DatabaseConnection.connect()

        try:
            await conn.execute("""
                               CREATE TABLE IF NOT EXISTS countries
                               (
                                   id SERIAL PRIMARY KEY,
                                   name TEXT NOT NULL,
                                   region TEXT NOT NULL,
                                   population BIGINT NOT NULL
                               );
                               """)

        finally:
            await conn.close()