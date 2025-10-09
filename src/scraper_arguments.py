from disposition import Disposition
from furnished import Furnished

class ScraperArguments:
    dispositions: Disposition
    furnished_states: Furnished
    min_rent: float
    max_rent: float
    min_floor_space: float
    max_floor_space: float
    flatmate: bool
    
    def __init__(self, dispositions: Disposition, min_rent: float, max_rent: float, min_floor_space: float, max_floor_space: float, furnished_states: Furnished, flatmate: bool):
        self.dispositions = dispositions
        self.min_rent = min_rent
        self.max_rent = max_rent
        self.min_floor_space = min_floor_space
        self.max_floor_space = max_floor_space
        self.furnished_states = furnished_states
        self.flatmate = flatmate

    def get_defined_parameters(self):
        return ( (key, value) for key, value in self.__dict__.items() if not key.startswith("_") )
