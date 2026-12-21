# MANIM — Simple Text Animation Studio

Create a clean text animation with **Manim Community Edition**. Choose an animation style, background colour, optional background image, speed, and render quality from the terminal.

> One text object. One animation. No forced headings, subtitles, frames, or decorative clutter.

## Features

- **10 animation styles** — Write, Fade In, Slide Left, Slide Right, Rise Up, Drop Down, Zoom In, Grow from Center, Draw Outline, and Soft Reveal.
- **Optional background image** — use an image from your computer, or skip it.
- **Custom background colour** — enter a colour name or HEX value such as `#000000`, `#FFFFFF`, or `#101020`.
- **White text** displayed once on screen.
- **Animation speed** — Slow, Normal, or Fast.
- **Render quality** — 480p, 720p, or 1080p.
- Simple terminal-based setup; no need to edit the Python code for normal use.

## Preview of the workflow

When you run the program, it asks you to:

1. Enter the text you want to animate.
2. Select one of the 10 animation designs.
3. Choose whether to use a background image.
4. Enter the background colour.
5. Select animation speed and render quality.
6. Confirm and render the animation.

## Requirements

- Python installed on your computer (use a version supported by Manim Community Edition).
- Manim Community Edition.
- FFmpeg and other Manim dependencies are installed as required by your platform.

## Quick start — Windows PowerShell

Copy and run these commands one by one:

### 1. Clone the repository

```powershell
git clone https://github.com/erenyeager94/MANIM.git
```

### 2. Open the project folder

```powershell
cd MANIM
```

### 3. Install the required Python package

```powershell
py -m pip install -r requirements.txt
```

If your computer uses `python` instead of `py`, run:

```powershell
python -m pip install -r requirements.txt
```

### 4. Start the Animation Studio

```powershell
py main.py
```

Or:

```powershell
python main.py
```

Follow the prompts in the terminal to create your animation.

## macOS / Linux

```bash
git clone https://github.com/erenyeager94/MANIM.git
cd MANIM
python3 -m pip install -r requirements.txt
python3 main.py
```

## Using a background image

When asked **Use a background image?**, enter `y` to use one or `n` to continue with a plain colour.

If you choose `y`, enter the full path to an image on your computer. For example, on Windows:

```text
C:\Users\YourName\Pictures\background.png
```

The image file must exist on the computer doing the render. It is not downloaded automatically from GitHub.

## Render output

Manim saves rendered files inside the project's `media\videos\` directory. The exact subfolder depends on the selected quality.

## Project structure

```text
MANIM/
├── main.py
├── requirements.txt
├── README.md
├── .gitignore
└── LICENSE
```

## Troubleshooting

**Manim is not installed**

Run:

```powershell
py -m pip install -r requirements.txt
```

**The background image cannot be found**

Check that the path is correct and that the image exists on the same computer where you run the program.

**The render fails**

Read the Manim error shown in the terminal. Check that your Python version is supported by the installed Manim release and that its system dependencies are available.

## Built with

- Python
- [Manim Community Edition](https://www.manim.community/)

## Repository

[erenyeager94/MANIM](https://github.com/erenyeager94/MANIM)
