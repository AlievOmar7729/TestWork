from app.database.connection import DatabaseConnection
from app.models.country import CountryData


class CountryRepository:

    async def clear(self):

        conn = await DatabaseConnection.connect()

        await conn.execute("""
            DELETE FROM countries;
        """)

        await conn.close()

    async def save(self, country: CountryData):

        conn = await DatabaseConnection.connect()

        await conn.execute(
            """
            INSERT INTO countries(name, region, population)
            VALUES($1, $2, $3)
            """,
            country.name,
            country.region,
            country.population
        )

        await conn.close()

    async def save_all(self, countries: list[CountryData]):

        conn = await DatabaseConnection.connect()

        await conn.executemany(
            """
            INSERT INTO countries(name, region, population)
            VALUES($1, $2, $3)
            """,
            [
                (
                    country.name,
                    country.region,
                    country.population
                )
                for country in countries
            ]
        )

        await conn.close()

    async def get_region_statistics(self):
        conn = await DatabaseConnection.connect()

        rows = await conn.fetch("""
                                WITH ranked AS (SELECT region,
                                                       name,
                                                       population,

                                                       SUM(population)
                                                           OVER(PARTITION BY region) AS total_population, ROW_NUMBER()
                                        OVER(
                            PARTITION BY region
                            ORDER BY population DESC
                        ) AS max_rank, ROW_NUMBER()
                                        OVER(
                            PARTITION BY region
                            ORDER BY population ASC
                        ) AS min_rank

                                                FROM countries)

                                SELECT max.region,

                                       max.total_population,

                                       max.name       AS largest_country,

                                       max.population AS largest_population,

                                       min.name       AS smallest_country,

                                       min.population AS smallest_population

                                FROM ranked max

            JOIN ranked min

                                ON max.region = min.region

                                WHERE
                                    max.max_rank = 1

                                  AND
                                    min.min_rank = 1

                                ORDER BY max.region;
                                """)

        await conn.close()

        return rows

    async def has_data(self) -> bool:

        conn = await DatabaseConnection.connect()

        try:
            result = await conn.fetchval("""
                                         SELECT EXISTS (SELECT 1
                                                        FROM countries LIMIT 1);
                                         """)

            return result

        except Exception:
            return False

        finally:
            await conn.close()