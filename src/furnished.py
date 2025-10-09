from enum import Flag, auto


class Furnished(Flag):
    NONE        = 0
    NOT         = auto()
    PARTLY      = auto()
    FULLY       = auto()
