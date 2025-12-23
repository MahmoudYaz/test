from typing import List
from .board import Board
from .models import Block, BlockAction
from .enums import ActionType, Direction
from .utils import ask_int, ask_yes_no, ask_choice
from .models import RatingCriteria

class GameSetup:
    @staticmethod
    def default_board() -> Board:
        width, height =3, 4
        board = Board(width, height)
    
        board.add_goal(0, 0)
        board.add_goal(2, 1)
        board.add_goal(0, 2)
        board.add_goal(2, 3)
    
        a = Block(
            x=2, y=0, movable=True, name="1",
            actions=[BlockAction(kind=ActionType.PUSH, direction=Direction.DOWN)]
        )

        b = Block(
            x=0, y=2, movable=True, name="2",
            actions=[BlockAction(kind=ActionType.PULL, direction=Direction.UP)]
        )

        c = Block(
            x=1, y=2, movable=True, name="3",
            actions=[BlockAction(kind=ActionType.PULL, direction=Direction.DOWN)]
        )

        d = Block(
            x=0, y=3, movable=True, name="4",
            actions=[
                BlockAction(kind=ActionType.PUSH, direction=Direction.UP),
                BlockAction(kind=ActionType.PUSH, direction=Direction.RIGHT)
            ]
        )

    
        board.add_block(a)
        board.add_block(b)
        board.add_block(c)
        board.add_block(d)
        try:
            criteria = RatingCriteria(
                moves_3=4,  
                moves_2=6,   
                time_3=30.0, 
                time_2=60.0  
            )
            board.set_criteria(criteria)
        except Exception as e:
            print(f"[!] Could not assign rating criteria: {e}")        
        return board


    @staticmethod
    def custom_board() -> Board:
        print("=== Custom Board Input ===")
        w = ask_int("Enter board width (min 3 , max 10): ", 3 ,10)
        h = ask_int("Enter board height (min 3 , max 10): ", 3 ,10)
        board = Board(w, h)

        goals_count = ask_int("Number of goals (at least 2): ", 2,(w*h*30)/100,"30% of cells")
        for i in range(goals_count):
            while True:
                print(f"Goal #{i+1}")
                x = ask_int("x: ", 0, w - 1)
                y = ask_int("y: ", 0, h - 1)
                if (x, y) in board.goals:
                    print(f"[!] A goal already exists at ({x},{y}). Please enter different coordinates.")
                    continue
                board.add_goal(x, y)
                break

        blocksCount = ask_int(
            "Number of blocks (equals number of goals): ",
            None,
            None,
            None,
            equal="==",
            x_count=goals_count
        )
        for i in range(blocksCount):
            print(f"\nBlock #{i+1}")
            name = input("Name (optional): ").strip() or f"Block{i+1}"

            while True:
                x = ask_int("x: ", 0, w - 1)
                y = ask_int("y: ", 0, h - 1)
                if board.grid[y][x].block is not None:
                    print(f"[!] A block already exists at ({x},{y}). Try again.")
                    continue
                break

            movable = ask_yes_no("Is movable (y/n): ")

            actions: List[BlockAction] = []
            if movable:
                actionsCount = ask_int("Number of actions (1–4): ", 1, 4)
                used_directions = set()
                for j in range(actionsCount):
                    while True:
                        print(f"Action #{j+1}")
                        direction = ask_choice(
                            "Direction (up/down/left/right): ",
                            {"up": Direction.UP, "down": Direction.DOWN, "left": Direction.LEFT, "right": Direction.RIGHT}
                        )

                        if direction in used_directions:
                            print(f"[!] Direction '{direction.value}' already added. Please choose a different direction.")
                            continue

                        kind = ask_choice(
                            "Type (push/pull): ",
                            {"push": ActionType.PUSH, "pull": ActionType.PULL}
                        )

                        used_directions.add(direction)
                        actions.append(BlockAction(kind=kind, direction=direction))
                        break

            block = Block(x, y, movable, actions, name)
            board.add_block(block)

        print("\n⭐ Optional: Set rating criteria for your custom level ⭐")
        if ask_yes_no("Do you want to set star rating criteria? (y/n): "):
            try:
                moves_3 = ask_int("Enter max moves for 3 stars: ", 1)
                moves_2 = ask_int("Enter max moves for 2 stars (>= moves for 3 stars): ", moves_3)
                time_3 = ask_int("Enter max time (seconds) for 3 stars: ", 1)
                time_2 = ask_int("Enter max time (seconds) for 2 stars (>= time for 3 stars): ", time_3)

                criteria = RatingCriteria(
                    moves_3=moves_3,
                    moves_2=moves_2,
                    time_3=float(time_3),
                    time_2=float(time_2)
                )
                board.set_criteria(criteria)
                print("✅ Rating criteria saved successfully!\n")

            except Exception as e:
                print(f"[!] Could not assign rating criteria: {e}")
        else:
            print("Skipping rating criteria setup.\n")
        return board
