from typing import List, Tuple
from .board import Board
from .models import Block, BlockAction
from .enums import Direction, ActionType


class ActionResolver:
    def __init__(self, board: "Board"):
        self.board = board

    def activate_block(self, block: "Block") -> None:
        for action in block.actions:
            dx, dy = self._direction_to_offset(action.direction)

            if action.kind == ActionType.PUSH:
                line_blocks = self._collect_in_line(block.x, block.y, dx, dy)
                if not line_blocks:
                    continue
                self._apply_push(line_blocks, dx, dy)
            elif action.kind == ActionType.PULL:
                # For PULL, collect blocks in the opposite direction
                line_blocks = self._collect_in_line(block.x, block.y, -dx, -dy)
                if not line_blocks:
                    continue
                self._apply_pull(line_blocks, dx, dy)


    def _direction_to_offset(self, direction: Direction) -> tuple[int, int]:
        if direction == Direction.UP:
            return (0, -1)
        elif direction == Direction.DOWN:
            return (0, 1)
        elif direction == Direction.LEFT:
            return (-1, 0)
        elif direction == Direction.RIGHT:
            return (1, 0)
        else:
            raise ValueError(f"Unknown direction: {direction}")

    def _collect_in_line(self, start_x: int, start_y: int, dx: int, dy: int) -> List["Block"]:
        blocks: List[Block] = []
        x, y = start_x, start_y

        while True:
            x += dx
            y += dy
            if not (0 <= x < self.board.width and 0 <= y < self.board.height):
                break

            cell = self.board.grid[y][x]
            if cell.block is not None:
                blocks.append(cell.block)

        return blocks

    def _apply_push(self, blocks: List["Block"], dx: int, dy: int) -> None:
        for b in reversed(blocks):
            nx = b.x + dx
            ny = b.y + dy
            if not (0 <= nx < self.board.width and 0 <= ny < self.board.height):
                continue
            if self.board.grid[ny][nx].block is not None:
                continue
            self.board.grid[b.y][b.x].block = None
            self.board.grid[ny][nx].block = b
            b.x = nx
            b.y = ny


    def _apply_pull(self, blocks: List["Block"], dx: int, dy: int) -> None:
        for b in blocks:
            # PULL moves blocks TOWARDS the direction (not away)
            nx = b.x + dx
            ny = b.y + dy

            if not (0 <= nx < self.board.width and 0 <= ny < self.board.height):
                continue

            if self.board.grid[ny][nx].block is not None:
                continue

            self.board.grid[b.y][b.x].block = None
            self.board.grid[ny][nx].block = b
            b.x = nx
            b.y = ny


    def apply_single_action(self, block: Block, action: BlockAction):
        dx, dy = self._direction_to_offset(action.direction)

        if action.kind == ActionType.PUSH:
            line_blocks = self._collect_in_line(block.x, block.y, dx, dy)
            self._apply_push(line_blocks, dx, dy)
        else:
            # For PULL, collect blocks in the opposite direction
            line_blocks = self._collect_in_line(block.x, block.y, -dx, -dy)
            self._apply_pull(line_blocks, dx, dy)
