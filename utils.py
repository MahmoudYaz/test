from typing import Optional, Dict

from typing import Optional
import shutil
from termcolor import colored
def ask_int(prompt: str,
            min_val: Optional[int] = None,
            max_val: Optional[int] = None,
            text_instead_max_val: Optional[str] = None,
            equal: Optional[str] = None,
            x_count: Optional[int] = None,
       
            allow_restart: bool = False,allow_undo: bool = False) -> int:
    while True:
        raw = input(prompt).strip().lower()

        if raw in ("restart", "r"):
            if allow_restart:
                raise KeyboardInterrupt("restart")
            else:
                print("Invalid integer. Try again.")
                continue
        if raw in ("undo", "u"):
            if allow_undo:
                raise KeyboardInterrupt("undo")
            else:
                print("Invalid integer. Try again.")
                continue
        if raw == "next":
            raise KeyboardInterrupt("next")

        try:
            val = int(raw)

            if min_val is not None and val < min_val:
                print(f"Value must be >= {min_val}")
                continue

            if max_val is not None and val > max_val:
                print(f"Value must be <= {text_instead_max_val if text_instead_max_val else max_val}")
                continue

            if equal == "==" and x_count is not None and val != x_count:
                print(f"Value must be = {x_count}")
                continue

            return val

        except ValueError:
            print("Invalid integer. Try again.")


def ask_yes_no(prompt: str) -> bool:
    while True:
        val = input(prompt).strip().lower()
        if val in ("y", "yes"):
            return True
        if val in ("n", "no"):
            return False
        print("Enter y or n.")


def ask_choice(prompt: str, options: Dict[str, object]):
    keys = "/".join(options.keys())
    while True:
        val = input(prompt).strip().lower()
        if val in options:
            return options[val]
        print(f"Invalid choice. Options: {keys}")


def print_centered(text: str, color: str = None):
    from termcolor import colored
    width = shutil.get_terminal_size().columns
    lines = text.split("\n")
    for line in lines:
        if color:
            print(colored(line.center(width), color))
        else:
            print(line.center(width))
            
def print_time_summary(start_time: float, end_time: float):
    elapsed = end_time - start_time
    minutes = int(elapsed // 60)
    seconds = int(elapsed % 60)

    if minutes == 0:
        time_msg = f"⏱️  Time taken: {seconds} second{'s' if seconds != 1 else ''}."
    else:
        time_msg = f"⏱️  Time taken: {minutes} minute{'s' if minutes != 1 else ''} and {seconds} second{'s' if seconds != 1 else ''}."

    print_centered(colored(time_msg, "cyan", attrs=["bold"]))