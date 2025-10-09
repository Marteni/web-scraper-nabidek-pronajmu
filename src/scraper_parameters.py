from enum import Flag, auto


class ScraperParameters(Flag):
    NONE                = 0
    DISPOSITIONS        = auto()
    MIN_RENT            = auto()
    MAX_RENT            = auto()
    MIN_FLOOR_SPACE     = auto()
    MAX_FLOOR_SPACE     = auto()
    FURNISHED_STATES    = auto()
    FLATMATE            = auto()
