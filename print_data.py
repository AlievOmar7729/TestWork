import asyncio

from app.database.repository import CountryRepository
from app.services.data_printer import DataPrinter


async def main():

    repository = CountryRepository()

    printer = DataPrinter(repository)

    await printer.run()


if __name__ == "__main__":
    asyncio.run(main())