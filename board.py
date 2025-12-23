from typing import List, Tuple,Optional
from .models import Block, Cell
from .enums import CellKind
from termcolor import colored
from .models import RatingCriteria

class Board:
    def __init__(self, width: int, height: int):
        if width <= 0 or height <= 0:
            raise ValueError("Board size must be positive.")
        self.width = width
        self.height = height
        self.grid: List[List[Cell]] = [[Cell() for _ in range(width)] for _ in range(height)]
        self.goals: set[Tuple[int, int]] = set()
        self.blocks: List[Block] = []
        self.criteria: Optional[RatingCriteria] = None
    def set_criteria(self, criteria: RatingCriteria):
       try:
           self.criteria = criteria
       except Exception as e:
        print(f"[!] Could not set rating criteria: {e}")       
    def add_goal(self, x: int, y: int) -> None:
        self._check_bounds(x, y)
        if (x, y) in self.goals:
            raise ValueError(f"Goal already exists at ({x},{y}).")
        self.goals.add((x, y))
        self.grid[y][x].kind = CellKind.GOAL

    def add_block(self, block: Block) -> None:
        self._check_bounds(block.x, block.y)
        if self.grid[block.y][block.x].block is not None:
            raise ValueError(f"A block already exists at ({block.x},{block.y}).")
        self.blocks.append(block)
        self.grid[block.y][block.x].block = block


    def _check_bounds(self, x: int, y: int) -> None:
        if not (0 <= x < self.width and 0 <= y < self.height):
            raise ValueError(f"Coordinates ({x},{y}) out of board bounds.")
        

    def is_win(self) -> bool:
        for (x, y) in self.goals:
            cell = self.grid[y][x]
            if cell.block is None:
                return False
        return True


    def render(self) -> str:
        lines = [ ]
        border = colored("#" * (self.width * 10), "cyan")
        lines.append(border)
        lines.append("")
    
        for y in range(self.height):
            row = []
            for x in range(self.width):
                cell = self.grid[y][x]
    
                if cell.block and cell.kind == CellKind.GOAL:
                    symbol = cell.block.symbol()
                    color = "green" if cell.block.movable else "red"
                    symbol = colored(symbol, color, "on_yellow")
    
                elif cell.block:
                    symbol = cell.block.symbol()
                    color = "green" if cell.block.movable else "red"
    
                elif cell.kind == CellKind.GOAL:
                    symbol = "G"
                    color = "yellow"
    
                else:
                    symbol = "."
                    color = "white"
    
                row.append(colored(symbol, color))
    
            row_str = f"{(' ' * 10).join(row)}"
            lines.append(row_str)
            lines.append("")
            lines.append("")
    
        lines.append(border)
        return "\n".join(lines)




    def print(self, show_blocks: bool = True) -> None:
        print(self.render())
        if show_blocks and self.blocks:
            print("\nBlocks:")
            for b in self.blocks:
                tag = b.name or f"({b.x},{b.y})"
                print(f"- {tag:10s} at ({b.x},{b.y}) | {'Movable' if b.movable else 'Static'} | actions={b.actions_display()}")
