import copy

class GameState:
    def __init__(self, board, moves=0, parent=None, action=None):
        self.board = board
        self.moves = moves
        self.parent = parent
        self.action = action
        self.g_cost = 0  

    def clone(self):
        return GameState(
            copy.deepcopy(self.board),
            self.moves,
            parent=self.parent,
            action=self.action
        )

    def is_goal(self):
        return self.board.is_win()

    def key(self):
   
        blocks_info = []
        for b in self.board.blocks:
            blocks_info.append((b.name, b.x, b.y))
        return tuple(sorted(blocks_info))
        
