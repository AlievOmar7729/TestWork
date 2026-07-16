import asyncio
import sys

from app.database.init_db import DatabaseInitializer
from app.database.repository import CountryRepository
from app.parsers.parser_provider import ParserProvider
from app.services.data_loader import DataLoader


async def main():

    db = DatabaseInitializer()
    await db.create_tables()

    parser = ParserProvider.create()

    repository = CountryRepository()

    loader = DataLoader(
        parser,
        repository
    )

    await loader.run()

    print("Done")


if __name__ == "__main__":

    try:
        asyncio.run(main())

    except ValueError as e:
        print(f"Configuration error: {e}")
        sys.exit(1)

    except Exception as e:
        print(f"Unexpected error: {e}")
        sys.exit(1)