import aiohttp
from bs4 import BeautifulSoup

from app.models.country import CountryData
from app.parsers.base import CountryParser

URL = "https://statisticstimes.com/demographics/countries-by-population.php"


class StatisticsParser(CountryParser):

    HEADERS = {
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/138.0.0.0 Safari/537.36"
        )
    }

    async def parse(self) -> list[CountryData]:

        async with aiohttp.ClientSession(headers=self.HEADERS) as session:

            async with session.get(URL) as response:

                if response.status != 200:
                    raise Exception(
                        f"StatisticsTimes returned HTTP {response.status}"
                    )

                html = await response.text()

        soup = BeautifulSoup(html, "lxml")

        table = soup.find("table", id="table_id")

        if table is None:
            raise Exception("Countries table not found.")

        countries: list[CountryData] = []

        rows = table.find_all("tr")[1:]

        for row in rows:

            cells = row.find_all("td")

            if len(cells) < 9:
                continue

            try:

                country = cells[0].get_text(" ", strip=True)

                population = (
                    cells[1]
                    .get_text(strip=True)
                    .replace(",", "")
                    .replace(" ", "")
                )

                region = cells[8].get_text(" ", strip=True)

                countries.append(
                    CountryData(
                        name=country,
                        region=region,
                        population=int(population)
                    )
                )

            except (ValueError, IndexError):
                continue

        if not countries:
            raise Exception("No countries were parsed.")

        return countries