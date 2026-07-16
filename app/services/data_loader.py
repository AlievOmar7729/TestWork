class DataLoader:

    def __init__(self, parser, repository):

        self.parser = parser
        self.repository = repository

    async def run(self):

        countries = await self.parser.parse()

        await self.repository.clear()

        await self.repository.save_all(countries)