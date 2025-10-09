from abc import abstractmethod
from typing import Any

from requests import Response

from config import key_to_parameter_map
from disposition import Disposition
from furnished import Furnished
from scraper_arguments import ScraperArguments
from scraper_parameters import ScraperParameters
from scrapers.rental_offer import RentalOffer
from utils import flatten


class ScraperBase():
    """Hlavní třída pro získávání aktuálních nabídek pronájmu bytů z různých služeb
    """

    user_agent = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/111.0.0.0 Safari/537.36"
    headers = {"User-Agent": user_agent}

    @property
    @abstractmethod
    def name(self) -> str:
        pass

    @property
    @abstractmethod
    def logo_url(self) -> str:
        pass

    @property
    @abstractmethod
    def color(self) -> int:
        pass

    @property
    @abstractmethod
    def parameter_to_key_map(self) -> dict[ScraperParameters, Any]:
        pass

    @property
    @abstractmethod
    def disposition_mapping(self) -> dict[Disposition, Any]:
        pass

    @property
    @abstractmethod
    def furnished_states_mapping(self) -> dict[Furnished, Any]:
        pass

    def __init__(self, scraper_arguments: ScraperArguments) -> None:
        self.scraper_arguments = scraper_arguments

    def get_dispositions_data(self) -> list:
        return list(flatten([self.disposition_mapping[d] for d in self.scraper_arguments.dispositions]))

    def get_furnished_data(self) -> list:
        return list(flatten([self.furnished_states_mapping[d] for d in self.scraper_arguments.furnished_states]))
    
    def map_properties(self):
        destination_dict = {}
        
        for parameter_key, parameter_value in self.scraper_arguments.get_defined_parameters():
            parameter_as_enum = key_to_parameter_map[parameter_key]
            if parameter_key in key_to_parameter_map and parameter_as_enum in self.parameter_to_key_map:
                destination_dict[self.parameter_to_key_map[parameter_as_enum]] = parameter_value
        
        return destination_dict

    @abstractmethod
    def build_response() -> Response:
        """Vytvoří a pošle dotaz na server pro získání nabídek podle nakonfigurovaných parametrů

        Raises:
            NotImplementedError: Pokud potomek neimplementuje tuto metodu

        Returns:
            Response: Odpověď nabídkového serveru obsahující neparsované nabídky
        """
        raise NotImplementedError("Server request builder is not implemeneted")

    @abstractmethod
    def get_latest_offers() -> list[RentalOffer]:
        """Načte a vrátí seznam nejnovějších nabídek bytů k pronájmu z dané služby

        Raises:
            NotImplementedError: Pokud potomek neimplementuje tuto metodu

        Returns:
            list[RentalOffer]: Seznam nabízených bytů k pronájmu
        """
        raise NotImplementedError("Fetching new results is not implemeneted")
