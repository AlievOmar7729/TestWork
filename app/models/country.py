from dataclasses import dataclass


@dataclass
class CountryData:

    name: str
    region: str
    population: int