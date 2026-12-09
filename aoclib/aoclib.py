from dataclasses import dataclass
from functools import total_ordering


@total_ordering
@dataclass
class Vec2:
    x: int | float
    y: int | float

    def __eq__(self, other):
        if not isinstance(other, Vec2):
            return NotImplemented
        return (self.x, self.y) == (other.x, other.y)

    def __hash__(self):
        return hash((self.x, self.y))

    def __lt__(self, other):
        if not isinstance(other, Vec2):
            return NotImplemented
        return (self.x, self.y) < (other.x, other.y)

    def __add__(self, other):
        if not isinstance(other, Vec2):
            return NotImplemented
        return Vec2(self.x + other.x, self.y + other.y)

    def __sub__(self, other):
        if not isinstance(other, Vec2):
            return NotImplemented
        return Vec2(self.x - other.x, self.y - other.y)

    def __mul__(self, constant):
        if not isinstance(constant, (int, float)):
            return NotImplemented
        return Vec2(self.x * constant, self.y * constant)

    def __rmul__(self, constant):
        return self.__mul__(constant)

    def __neg__(self):
        return Vec2(-self.x, -self.y)


@total_ordering
@dataclass
class Vec3:
    x: int | float
    y: int | float
    z: int | float

    def __eq__(self, other):
        if not isinstance(other, Vec3):
            return NotImplemented
        return (self.x, self.y, self.z) == (other.x, other.y, other.z)

    def __hash__(self):
        return hash((self.x, self.y, self.z))

    def __lt__(self, other):
        if not isinstance(other, Vec3):
            return NotImplemented
        return (self.x, self.y, self.z) < (other.x, other.y, other.z)

    def __add__(self, other):
        if not isinstance(other, Vec3):
            return NotImplemented
        return Vec3(self.x + other.x, self.y + other.y, self.z + other.z)

    def __sub__(self, other):
        if not isinstance(other, Vec3):
            return NotImplemented
        return Vec3(self.x - other.x, self.y - other.y, self.z - other.z)

    def __mul__(self, constant):
        if not isinstance(constant, (int, float)):
            return NotImplemented
        return Vec3(self.x * constant, self.y * constant, self.z * constant)

    def __rmul__(self, constant):
        return self.__mul__(constant)

    def __neg__(self):
        return Vec3(-self.x, -self.y, -self.z)


NORTH = Vec2(0, -1)
SOUTH = Vec2(0, 1)
EAST = Vec2(1, 0)
WEST = Vec2(-1, 0)
FOUR_NEIGHBOR_OFFSETS = [NORTH, SOUTH, EAST, WEST]


class Grid:
    data: dict[Vec2, str]
    bounds: Vec2
    ignore: str

    def __init__(self, lines: list[str], ignore: str = ".") -> None:
        self.parse(lines, ignore)
        self.bounds = (
            Vec2(len(lines[0].strip()), len(lines)) if len(lines) > 0 else Vec2(0, 0)
        )

    def parse(self, lines: list[str], ignore: str = "."):
        """
        Parse a grid input into map from coordinate to character.

        Parameters:
            lines (list[str]): The lines read from the input file.
            ignore (str): A string of characters that will not get stored.

        Returns:
            dict[Vec2, str]: The mapping.
        """
        data = dict()
        for y, line in enumerate(lines):
            for x, c in enumerate(line.strip()):
                if c in ignore:
                    continue
                data[Vec2(x, y)] = c
        self.data = data

    def __str__(self) -> str:
        grid_str = ""
        for y in range(int(self.bounds.y)):
            for x in range(int(self.bounds.x)):
                if Vec2(x, y) in self.data:
                    grid_str += self.data[Vec2(x, y)]
                else:
                    grid_str += "."
            grid_str += "\n"
        return grid_str
