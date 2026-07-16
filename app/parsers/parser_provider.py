from app.config.settings import DATA_SOURCE

from app.parsers.wikipedia_parser import WikipediaParser
from app.parsers.statistics_parser import StatisticsParser


class ParserProvider:

    @staticmethod
    def create():

        if DATA_SOURCE == "wiki":
            return WikipediaParser()

        if DATA_SOURCE == "statistics":
            return StatisticsParser()

        raise ValueError("Unknown data source")