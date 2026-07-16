from abc import ABC, abstractmethod
from app.models.country import CountryData


class CountryParser(ABC):

    @abstractmethod
    async def parse(self) -> list[CountryData]:
        pass