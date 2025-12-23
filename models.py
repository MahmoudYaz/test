from dataclasses import dataclass, field
from typing import List, Optional
from .enums import Direction, ActionType, CellKind

@dataclass(frozen=True)
class BlockAction:
    kind: ActionType
    direction: Direction


class Cell:
    def __init__(self, kind: CellKind = CellKind.EMPTY):
        self.kind = kind
        self.block: Optional["Block"] = None


@dataclass
class Block:
    x: int
    y: int
    movable: bool = True
    actions: List[BlockAction] = field(default_factory=list)
    name: str = ""

    def symbol(self) -> str:
        return "B" if self.movable else "S"

    def actions_display(self) -> str:
        if not self.actions:
            return "-"
        return "  |  ".join(f"{a.direction.name.capitalize()},{a.kind.name.capitalize()}" for a in self.actions)
@dataclass
class RatingCriteria :
    moves_3: int      
    moves_2: int      
    time_3: float     
    time_2: float    

    def __post_init__(self):
        try:
            if self.moves_3 > self.moves_2:
                print("[!] Warning: moves_3 should be <= moves_2")
            if self.time_3 > self.time_2:
                print("[!] Warning: time_3 should be <= time_2")
        except Exception as e:
            print(f"[!] Rating validation error ignored: {e}")