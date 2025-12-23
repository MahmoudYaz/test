import copy
import pyfiglet
from .board import Board
from .models import Block
from .utils import ask_int, print_centered, ask_yes_no, print_time_summary
from .action_resolver import ActionResolver
from termcolor import colored
from .helper_ui import print_moves_summary
import time
from .helper_ui import print_star_rating


class Game:

    def __init__(self, board: Board):
        self.board = board
        self.resolver = ActionResolver(board)
        self._initial_board = copy.deepcopy(board)
        self._moves = 0
        self._history = []

   
    def _restart_level(self):
        self.board = copy.deepcopy(self._initial_board)
        self.resolver = ActionResolver(self.board)
        self._moves = 0
        print("\n🔄 Level restarted!\n")
        self.board.print()

    
    def run_solver(self, mode):
        from .solver import solve_bfs, solve_dfs, solve_ucs
        from .state import GameState

        print(f"\n🤖 Running {mode.upper()} solver...\n")

        gs = GameState(copy.deepcopy(self.board))

        if mode == "bfs":
            result = solve_bfs(gs)
        elif mode == "dfs":
            result = solve_dfs(gs)
        elif mode == "ucs":
            result = solve_ucs(gs)
        else:
            print(f"❌ Unknown solver mode: {mode}")
            return

        if not result["found"]:
            print("❌ No solution found.")
            return

        path = result["path"]

        print(f"\n✅ Solution found!")
        print(f"➡ Total steps: {len(path) - 1}")
        print(f"➡ Visited states: {result['visited_count']}")

        # UCS returns total_cost
        if "total_cost" in result and result["total_cost"] is not None:
            print(f"➡ Total cost: {result['total_cost']}")

        print()

        for i, st in enumerate(path):
            print(f"\n--- Step {i} ---")
            st.board.print()
            input("Press Enter for next step...")


    def select_block(self) -> Block:
        from .state import GameState
        from .get_next_states import get_next_states

        while True:
            print("\nChoose a movable block to move:\n")

            allow_restart = self._moves > 0


            raw_x = input("Enter X (type 'next', 'solve bfs', 'solve dfs', 'solve ucs'): ").strip().lower()

            if raw_x == "solve bfs":
                self.run_solver("bfs")
                return None

            if raw_x == "solve dfs":
                self.run_solver("dfs")
                return None

            if raw_x == "solve ucs":
                self.run_solver("ucs")
                return None

            if raw_x == "next":
                gs = GameState(self.board)
                next_states = get_next_states(gs)

                print(f"\n🔮 The number of possible cases is as follows: {len(next_states)}\n")
                for i, st in enumerate(next_states):
                    print(f"=== Case number {i+1} ===")
                    st.board.print()
                    print("\n")
                continue

            if raw_x in ("r", "restart"):
                self._restart_level()
                continue

            if raw_x in ("u", "undo"):
                self.undo()
                continue

            try:
                x = int(raw_x)
            except:
                print("[!] Invalid input.")
                continue

            if not (0 <= x < self.board.width):
                print("[!] X out of range.")
                continue

            raw_y = input("Enter Y (or type 'next'): ").strip().lower()

            if raw_y == "next":
                gs = GameState(self.board)
                next_states = get_next_states(gs)

                print(f"\n🔮 The number of possible cases is as follows: {len(next_states)}\n")
                for i, st in enumerate(next_states):
                    print(f"=== Case number {i+1} ===")
                    st.board.print()
                    print("\n")
                continue

            try:
                y = int(raw_y)
            except:
                print("[!] Invalid input.")
                continue

            if not (0 <= y < self.board.height):
                print("[!] Y out of range.")
                continue

          
            cell = self.board.grid[y][x]
            block = cell.block

            if block and block.movable:
                print(f"[✓] Movable block '{block.name or f'({x},{y})'}' selected.")
                return block
            else:
                print("[!] Invalid selection. Try again.")

  
    def activate_block(self, block: Block):
        print(f"\nActivating block '{block.name or f'({block.x},{block.y})'}'...")
        self._history.append(copy.deepcopy(self.board))
        self.resolver.activate_block(block)
        self._moves += 1


    def undo(self):
        if not self._history:
            print("\n⚠️ No moves to undo.\n")
            return

        self.board = self._history.pop()
        self.resolver = ActionResolver(self.board)

        print("\n⏪ Move undone.\n")
        self.board.print()

  
    def show_replay(self):
        print(colored("\n🎬 Replay of your moves:\n", "yellow", attrs=["bold"]))

        if len(self._history) <= 1:
            print(colored("No moves to replay yet.", "white"))
            return

        visible_states = self._history[1:]

        for i, state in enumerate(visible_states, start=1):
            print(colored(f"--- Move {i} ---", "cyan", attrs=["bold"]))
            state.print()
            if i != len(visible_states):
                input(colored("Press Enter for next move...", "white"))
            print("\n")


    def check_win(self) -> bool:
        return self.board.is_win()

 
    def start(self):
        print("\n=== Game Start ===")
        self.board.print()
        start_time = time.time()

        while True:
            block = self.select_block()
            if block is None:
               print("\n🛑 Solver finished. Game stopped.\n")
               return
            self.activate_block(block)
            self.board.print()

            if self.check_win():
                self._history.append(copy.deepcopy(self.board))
                end_time = time.time()
                banner = pyfiglet.figlet_format("You Win!", "slant")
                colored_banner = colored(banner, "green")
                print_centered(colored_banner)
                print_moves_summary(self._moves)
                print_time_summary(start_time, end_time)
                print_star_rating(self.board, self._moves, end_time - start_time)

                if ask_yes_no(colored("\n🎞️ Do you want to watch a replay of your moves? (y/n): ", "yellow")):
                    self.show_replay()
                break

            print("\nNo win yet. Choose another block.")
