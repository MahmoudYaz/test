import shutil
import pyfiglet
from termcolor import colored
from .utils import print_centered  

def print_game_tips():
    tips = [
        colored("💡 You can create your own custom level by typing 'y' when asked.", "cyan"),
        colored("💡 Or play the default level by typing 'n'.", "cyan"),
        "",
        colored("🎮 In the game:", "yellow"),
        colored("   • Type 'r' or 'restart' anytime after your first move to restart the level.", "white"),
        colored("   • Type 'u' or 'undo' anytime after your first move to undo your last move.", "white"),
        colored("   • Enter coordinates (X and Y) to move a block.", "white"),
        "",
        colored("🏁 Goal: Cover all goals (G) with blocks to win!", "green"),
        "",
        colored("📘 Symbols Legend:", "cyan"),
        colored("   • '.'  → Empty space", "white"),
        colored("   • 'G'  → Goal position", "yellow"),
        colored("   • 'S'  → Static block (cannot be moved)", "red"),
        colored("   • 'B'  → Movable block", "green"),
        colored("• 'B' or 'S' on yellow background → Block (movable or static) placed on a goal", "green","on_yellow"),
    ]

    print("\n")
    for line in tips:
        print_centered(line)

    print("\n\n")

    print_centered(colored("   Mr.Ahmad Abo Adas", "white", attrs=["bold"]))
    print("\n")


def print_game_title():
    terminal_width = shutil.get_terminal_size().columns

    deco_line = colored("✨" * 5 + "  Push & Pull Blocks  " + "✨" * 5, "cyan", attrs=["bold"])

    title = pyfiglet.figlet_format("Push & Pull Blocks", font="standard")
    colored_title = colored(title, color="blue")

    print("\n")
    print(deco_line.center(terminal_width))
    print("\n")

    for line in colored_title.splitlines():
        print(line.center(terminal_width))

    print("\n")
    print(deco_line.center(terminal_width))
    print("\n" * 2)

def print_moves_summary(moves: int):
    print("\n")
    msg = f"    You completed the level in {moves} move{'s' if moves != 1 else ''}! 🎯"
    colored_msg = colored(msg, "cyan", attrs=["bold"])
    print_centered(colored_msg)
    print("\n")



def print_star_rating(board, moves: int, elapsed_time: float):

    try:
        if not board.criteria:
            print_centered(colored("⭐ No rating criteria defined for this level.", "white"))
            return

        c = board.criteria
        stars = 1  

        if moves <= c.moves_3:
            stars = 3
        elif moves <= c.moves_2:
            stars = 2

        if elapsed_time <= c.time_3:
            stars = max(stars, 3)
        elif elapsed_time <= c.time_2:
            stars = max(stars, 2)

        if stars == 3:
            msg = colored("🌟🌟🌟  Perfect! 3 Stars!", "green", attrs=["bold"])
        elif stars == 2:
            msg = colored("🌟🌟  Great! 2 Stars!", "yellow", attrs=["bold"])
        else:
            msg = colored("🌟  Good effort! 1 Star!", "red", attrs=["bold"])

        print_centered(msg)

    except Exception as e:
        print_centered(colored(f"[!] Error in rating system: {e}", "red"))