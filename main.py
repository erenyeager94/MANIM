import os
import sys
import subprocess
from pathlib import Path

from manim import *


# ─────────────────────────────────────
# TERMINAL DESIGN
# ─────────────────────────────────────

TERM_GREEN = "\033[92m"
TERM_CYAN = "\033[96m"
TERM_WHITE = "\033[97m"
TERM_RED = "\033[91m"
TERM_DIM = "\033[90m"
TERM_RESET = "\033[0m"
TERM_BOLD = "\033[1m"


DESIGNS = {
    "1": "Write (text appears as if being written)",
    "2": "Fade In",
    "3": "Slide in from Left",
    "4": "Slide in from Right",
    "5": "Rise from Bottom",
    "6": "Drop from Top",
    "7": "Zoom In",
    "8": "Grow from Center",
    "9": "Draw Outline",
    "10": "Soft Reveal",
}

SPEEDS = {
    "1": ("Slow", 1.5),
    "2": ("Normal", 1.0),
    "3": ("Fast", 0.7),
}

QUALITIES = {
    "1": ("480p", "-pql"),
    "2": ("720p", "-pqm"),
    "3": ("1080p", "-pqh"),
}


def clear():
    os.system("cls" if os.name == "nt" else "clear")


def banner():
    print(f"""
{TERM_GREEN}{TERM_BOLD}
    ███╗   ███╗ █████╗ ███╗   ██╗██╗███╗   ███╗
    ████╗ ████║██╔══██╗████╗  ██║██║████╗ ████║
    ██╔████╔██║███████║██╔██╗ ██║██║██╔████╔██║
    ██║╚██╔╝██║██╔══██╗██║╚██╗██║██║██║╚██╔╝██║
    ██║ ╚═╝ ██║██║  ██║██║ ╚████║██║██║ ╚═╝ ██║
    ╚═╝     ╚═╝╚═╝  ╚═╝╚═╝  ╚═══╝╚═╝╚═╝     ╚═╝
{TERM_RESET}
{TERM_CYAN}          A N I M A T I O N   S T U D I O{TERM_RESET}
{TERM_DIM}          ───────────────────────────────{TERM_RESET}
""")


def ask(label, default=""):
    value = input(f"{TERM_CYAN}  {label}{TERM_DIM} [{default}]{TERM_RESET}: ").strip()
    return value or default


def select(label, options):
    print(f"\n{TERM_GREEN}  {label}{TERM_RESET}")
    for key, value in options.items():
        name = value[0] if isinstance(value, tuple) else value
        print(f"  {TERM_DIM}[{key}]{TERM_RESET} {TERM_WHITE}{name}{TERM_RESET}")

    while True:
        choice = input(f"\n{TERM_GREEN}  >> {TERM_RESET}").strip()
        if choice in options:
            return choice
        print(f"{TERM_RED}  Invalid selection. Try again.{TERM_RESET}")


def main():
    clear()
    banner()
    print(f"{TERM_GREEN}  [ SIMPLE TEXT ANIMATION STUDIO ]{TERM_RESET}\n")

    text_value = ask("Enter the text to animate", "Hello World")
    design = select("CHOOSE YOUR ANIMATION DESIGN", DESIGNS)

    use_image = ask("Use a background image? (y/n)", "n").lower()
    image_path = ""
    if use_image in ("y", "yes"):
        image_path = ask("Enter full image path", "")
        if image_path and not Path(image_path.strip('"')).expanduser().is_file():
            print(f"{TERM_RED}  Image not found. Continuing without an image.{TERM_RESET}")
            image_path = ""

    background_color = ask("Background colour (name or HEX)", "#000000")
    speed = select("ANIMATION SPEED", SPEEDS)
    quality = select("RENDER QUALITY", QUALITIES)

    print(f"\n{TERM_DIM}  ─────────────────────────────────────────{TERM_RESET}")
    print(f"{TERM_GREEN}  [ PROJECT CONFIGURED ]{TERM_RESET}")
    print(f"{TERM_DIM}  Design : {TERM_WHITE}{DESIGNS[design]}{TERM_RESET}")
    print(f"{TERM_DIM}  Background image : {TERM_WHITE}{'Yes' if image_path else 'No'}{TERM_RESET}")
    print(f"{TERM_DIM}  Background colour : {TERM_WHITE}{background_color}{TERM_RESET}")
    print(f"{TERM_DIM}  Quality : {TERM_WHITE}{QUALITIES[quality][0]}{TERM_RESET}")

    confirm = input(f"\n{TERM_GREEN}  Start rendering? (y/n): {TERM_RESET}").strip().lower()
    if confirm != "y":
        print(f"{TERM_DIM}  Session closed.{TERM_RESET}")
        return

    env = os.environ.copy()
    env["ANIM_TEXT"] = text_value
    env["ANIM_DESIGN"] = design
    env["ANIM_IMAGE"] = str(Path(image_path.strip('"')).expanduser()) if image_path else ""
    env["ANIM_BG_COLOR"] = background_color
    env["ANIM_SPEED"] = speed

    command = [
        sys.executable,
        "-m", "manim",
        QUALITIES[quality][1],
        str(Path(__file__).resolve()),
        "CustomAnimation",
    ]

    clear()
    banner()
    print(f"{TERM_GREEN}  [ RENDERING IN PROGRESS ]{TERM_RESET}\n")

    try:
        result = subprocess.run(command, env=env, check=False)
    except KeyboardInterrupt:
        print(f"\n{TERM_RED}  [ RENDER CANCELLED ]{TERM_RESET}")
        return
    except OSError as error:
        print(f"\n{TERM_RED}  [ COULD NOT START MANIM ]{TERM_RESET}")
        print(f"{TERM_DIM}  {error}{TERM_RESET}")
        print(f"{TERM_CYAN}  Check that Manim is installed in this Python environment.{TERM_RESET}")
        return

    if result.returncode == 0:
        print(f"\n{TERM_GREEN}  [ RENDER COMPLETE ]{TERM_RESET}")
        print(f"{TERM_CYAN}  Check the media/videos folder.{TERM_RESET}")
    else:
        print(f"\n{TERM_RED}  [ RENDER FAILED ]{TERM_RESET}")
        print(f"{TERM_DIM}  Manim exited with code {result.returncode}.{TERM_RESET}")


# ─────────────────────────────────────
# SINGLE TEXT ANIMATION
# ─────────────────────────────────────

class CustomAnimation(Scene):

    def construct(self):
        text_value = os.environ.get("ANIM_TEXT", "Hello World")
        design = os.environ.get("ANIM_DESIGN", "1")
        speed = SPEEDS.get(os.environ.get("ANIM_SPEED", "2"), SPEEDS["2"])[1]
        background_color = os.environ.get("ANIM_BG_COLOR", "#000000")
        image_path = os.environ.get("ANIM_IMAGE", "").strip()

        self.camera.background_color = background_color

        # Optional full-screen background image.
        if image_path and Path(image_path).is_file():
            background = ImageMobject(str(Path(image_path)))
            background.scale_to_fit_width(config.frame_width)
            if background.height < config.frame_height:
                background.scale_to_fit_height(config.frame_height)
            background.move_to(ORIGIN)
            self.add(background)

        # One simple white text object. No extra heading or subtitle.
        message = Text(
            text_value,
            color="#FFFFFF",
            font_size=64,
            weight="NORMAL",
        )
        message.scale_to_fit_width(config.frame_width - 1)
        message.move_to(ORIGIN)

        duration = 2 * speed

        if design == "1":
            self.play(Write(message), run_time=duration)
        elif design == "2":
            self.play(FadeIn(message), run_time=duration)
        elif design == "3":
            self.play(FadeIn(message, shift=LEFT * 2), run_time=duration)
        elif design == "4":
            self.play(FadeIn(message, shift=RIGHT * 2), run_time=duration)
        elif design == "5":
            self.play(FadeIn(message, shift=DOWN * 1.5), run_time=duration)
        elif design == "6":
            self.play(FadeIn(message, shift=UP * 1.5), run_time=duration)
        elif design == "7":
            self.play(ZoomIn(message), run_time=duration)
        elif design == "8":
            self.play(GrowFromCenter(message), run_time=duration)
        elif design == "9":
            self.play(Create(message), run_time=duration)
        elif design == "10":
            self.play(FadeIn(message, scale=0.6), run_time=duration)
        else:
            self.play(FadeIn(message), run_time=duration)

        self.wait(2)


if __name__ == "__main__":
    main()
