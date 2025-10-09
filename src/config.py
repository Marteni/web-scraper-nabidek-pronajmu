import functools
import operator
import os
from pathlib import Path

import environ
from dotenv import load_dotenv

from disposition import Disposition
from furnished import Furnished
from scraper_arguments import ScraperArguments
from scraper_parameters import ScraperParameters

load_dotenv(".env")

app_env = os.getenv("APP_ENV")
if app_env:
    load_dotenv(".env." + app_env, override=True)

load_dotenv(".env.local", override=True)

_str_to_disposition_map = {
    "1+kk": Disposition.FLAT_1KK,
    "1+1": Disposition.FLAT_1,
    "2+kk": Disposition.FLAT_2KK,
    "2+1": Disposition.FLAT_2,
    "3+kk": Disposition.FLAT_3KK,
    "3+1": Disposition.FLAT_3,
    "4+kk": Disposition.FLAT_4KK,
    "4+1": Disposition.FLAT_4,
    "5++": Disposition.FLAT_5_UP,
    "others": Disposition.FLAT_OTHERS
}

def dispositions_converter(raw_disps: str):
    return functools.reduce(operator.or_, map(lambda d: _str_to_disposition_map[d], raw_disps.split(",")), Disposition.NONE)

_str_to_furnished_map = {
    "unfurnished": Furnished.NOT,
    "partlyFurnished": Furnished.PARTLY,
    "fullyFurnished": Furnished.FULLY
}

def furnished_converter(raw_disps: str):
    return functools.reduce(operator.or_, map(lambda d: _str_to_furnished_map[d], raw_disps.split(",")), Furnished.NONE)

@environ.config(prefix="")
class Config:
    debug: bool = environ.bool_var()
    found_offers_file: Path = environ.var(converter=Path)
    refresh_interval_daytime_minutes: int = environ.var(converter=int)
    refresh_interval_nighttime_minutes: int = environ.var(converter=int)
    dispositions: Disposition = environ.var(converter=dispositions_converter)
    embed_batch_size: int = environ.var(converter=int, default=1)
    furnished_states: Furnished = environ.var(converter=furnished_converter)
    min_rent: float = environ.var(converter=float)
    max_rent: float = environ.var(converter=float)
    min_floor_space: float = environ.var(converter=float)
    max_floor_space: float = environ.var(converter=float)
    flatmate: bool = environ.bool_var()
    scraper_arguments: ScraperArguments = ScraperArguments(
        dispositions,
        min_rent,
        max_rent,
        min_floor_space,
        max_floor_space,
        furnished_states,
        flatmate
    )

    @environ.config()
    class Discord:
        token = environ.var()
        offers_channel = environ.var(converter=int)
        dev_channel = environ.var(converter=int)

    discord: Discord = environ.group(Discord)

config: Config = Config.from_environ()

key_to_parameter_map = {
    "dispositions": ScraperParameters.DISPOSITIONS,
    "furnished_states": ScraperParameters.FURNISHED_STATES,
    "min_rent": ScraperParameters.MIN_RENT,
    "max_rent": ScraperParameters.MAX_RENT,
    "min_floor_space": ScraperParameters.MIN_FLOOR_SPACE,
    "max_floor_space": ScraperParameters.MAX_FLOOR_SPACE,
    "flatmate": ScraperParameters.FLATMATE
}
