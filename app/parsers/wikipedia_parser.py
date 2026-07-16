import aiohttp
from bs4 import BeautifulSoup

from app.models.country import CountryData
from app.parsers.base import CountryParser

URL = "https://en.wikipedia.org/w/index.php?title=List_of_countries_by_population_(United_Nations)&oldid=1215058959"


class WikipediaParser(CountryParser):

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
                        f"Wikipedia returned HTTP {response.status}"
                    )

                html = await response.text()

        soup = BeautifulSoup(html, "lxml")

        table = soup.find("table", class_="wikitable")

        if table is None:
            raise Exception("Population table not found.")

        countries: list[CountryData] = []

        rows = table.find("tbody").find_all("tr")[1:]

        for row in rows:

            cells = row.find_all("td")

            if len(cells) < 5:
                continue

            try:

                country = cells[0].get_text(" ", strip=True)

                population = (
                    cells[2]
                    .get_text(strip=True)
                    .replace(",", "")
                    .replace(" ", "")
                )

                region = cells[4].get_text(" ", strip=True)

                countries.append(
                    CountryData(
                        name=country,
                        region=region,
                        population=int(population)
                    )
                )

            except Exception:
                continue

        if not countries:
            raise Exception("No countries were parsed.")

        return countries