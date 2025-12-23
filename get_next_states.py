# state_generator.py

import copy
from .state import GameState
from .action_resolver import ActionResolver

def get_next_states(game_state: GameState):
    
    board = game_state.board
    next_states = []

    for block in board.blocks:
        if not block.movable:
            continue

        for action in block.actions:

            new_state = game_state.clone()

            new_board = new_state.board

            new_block = new_board.grid[block.y][block.x].block

            resolver = ActionResolver(new_board)
            resolver.apply_single_action(new_block, action)

            new_state.moves += 1

            next_states.append(new_state)

    return next_states


