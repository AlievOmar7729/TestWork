class DataPrinter:

    def __init__(self, repository):
        self.repository = repository

    async def run(self):

        if not await self.repository.has_data():
            print("Database is empty.")
            print("Run:")
            print("docker compose up get_data")
            return

        result = await self.repository.get_region_statistics()

        for row in result:

            print(f"Region: {row['region']}")
            print(f"Total population: {row['total_population']}")
            print(f"Largest country: {row['largest_country']}")
            print(f"Largest population: {row['largest_population']}")
            print(f"Smallest country: {row['smallest_country']}")
            print(f"Smallest population: {row['smallest_population']}")
            print("-" * 40)