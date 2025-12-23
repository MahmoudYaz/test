from enum import Enum

class Direction(Enum):
    UP = "up"
    DOWN = "down"
    LEFT = "left"
    RIGHT = "right"

class ActionType(Enum):
    PUSH = "push"
    PULL = "pull"

class CellKind(Enum):
    EMPTY = "."
    GOAL = "G"
