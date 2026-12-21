import os
import sys
import random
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


THEMES = {
    "1": {
        "name": "Neon Blue",
        "bg": "#080B18",
        "colors": ["#00E5FF", "#7B2FFF", "#FF3CAC"],
    },
    "2": {
        "name": "Cyberpunk",
        "bg": "#10051D",
        "colors": ["#FF00C8", "#00F5FF", "#FFEA00"],
    },
    "3": {
        "name": "Dark Green",
        "bg": "#050D09",
        "colors": ["#00FF88", "#00BFA5", "#A3FF12"],
    },
    "4": {
        "name": "Purple",
        "bg": "#100B20",
        "colors": ["#B388FF", "#7C4DFF", "#E040FB"],
    },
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


def ask(label, default):
    value = input(f"{TERM_CYAN}  {label} {TERM_DIM}[{default}]{TERM_RESET}: ").strip()
    return value or default


def select(label, options):
    print(f"\n{TERM_GREEN}  {label}{TERM_RESET}")

    for key, value in options.items():
        name = value[0] if isinstance(value, tuple) else value["name"]
        print(f"  {TERM_DIM}[{key}]{TERM_RESET} {TERM_WHITE}{name}{TERM_RESET}")

    while True:
        choice = input(f"\n{TERM_GREEN}  >> {TERM_RESET}").strip()

        if choice in options:
            return choice

        print(f"{TERM_RED}  Invalid selection.{TERM_RESET}")


def main():
    clear()
    banner()

    print(f"{TERM_GREEN}  [ SYSTEM READY ]{TERM_RESET}\n")

    title = ask("Enter heading", "HELLO, WORLD!")
    subtitle = ask("Enter subtitle", "WELCOME TO MY WORLD")

    theme = select("SELECT THEME", THEMES)
    speed = select("ANIMATION SPEED", SPEEDS)
    quality = select("RENDER QUALITY", QUALITIES)

    print(f"\n{TERM_DIM}  ─────────────────────────────────────{TERM_RESET}")
    print(f"{TERM_GREEN}  [ PROJECT CONFIGURED ]{TERM_RESET}")
    print(f"{TERM_DIM}  Heading : {TERM_WHITE}{title}{TERM_RESET}")
    print(f"{TERM_DIM}  Theme   : {TERM_WHITE}{THEMES[theme]['name']}{TERM_RESET}")
    print(f"{TERM_DIM}  Quality : {TERM_WHITE}{QUALITIES[quality][0]}{TERM_RESET}")

    confirm = input(f"\n{TERM_GREEN}  Start rendering? (y/n): {TERM_RESET}")

    if confirm.strip().lower() != "y":
        print(f"\n{TERM_DIM}  Session closed.{TERM_RESET}")
        return

    env = os.environ.copy()
    env["ANIM_TITLE"] = title
    env["ANIM_SUBTITLE"] = subtitle
    env["ANIM_THEME"] = theme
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
# ANIMATION
# ─────────────────────────────────────

class CustomAnimation(Scene):

    def construct(self):

        title_text = os.environ.get("ANIM_TITLE", "HELLO, WORLD!")
        subtitle_text = os.environ.get("ANIM_SUBTITLE", "WELCOME TO MY WORLD")

        theme = THEMES.get(os.environ.get("ANIM_THEME", "1"), THEMES["1"])
        speed = SPEEDS.get(os.environ.get("ANIM_SPEED", "2"), SPEEDS["2"])[1]

        self.camera.background_color = theme["bg"]
        colors = theme["colors"]

        random.seed(42)

        particles = VGroup(*[
            Dot(
                [random.uniform(-6, 6), random.uniform(-3.3, 3.3), 0],
                radius=0.025,
                color=random.choice(colors)
            )
            for _ in range(35)
        ])

        self.play(FadeIn(particles), run_time=1 * speed)

        title = Text(
            title_text,
            font_size=66,
            weight="BOLD"
        ).set_color_by_gradient(*colors)

        title.scale_to_fit_width(min(title.width, 11))
        title.move_to(UP * 0.7)

        frame = SurroundingRectangle(
            title,
            color=colors[0],
            buff=0.3,
            corner_radius=0.15
        )

        subtitle = Text(
            subtitle_text,
            font_size=22,
            color=WHITE
        )

        subtitle.scale_to_fit_width(min(subtitle.width, 11))
        subtitle.next_to(frame, DOWN, buff=0.55)

        underline = Line(
            LEFT * 2,
            RIGHT * 2,
            color=colors[1]
        ).next_to(subtitle, DOWN, buff=0.4)

        self.play(Write(title), run_time=2 * speed)
        self.play(Create(frame), run_time=0.8 * speed)
        self.play(FadeIn(subtitle), run_time=1 * speed)
        self.play(GrowFromCenter(underline), run_time=0.8 * speed)

        self.play(
            Indicate(title, color=colors[0]),
            run_time=1.2 * speed
        )

        self.wait(2)

        self.play(
            FadeOut(VGroup(title, frame, subtitle, underline, particles)),
            run_time=1.2 * speed
        )


if __name__ == "__main__":
    main()
