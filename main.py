
from .setup import GameSetup
from .game import Game
from .utils import ask_yes_no
from .helper_ui import print_game_tips,print_game_title


def main():
    print_game_title()
    print_game_tips()
    custom = ask_yes_no("Do you want to create a custom level? (y/n): ")
    if custom:
        board = GameSetup.custom_board()
    else:
        board = GameSetup.default_board()

    game = Game(board)
    game.start()


if __name__ == "__main__":
    main()
