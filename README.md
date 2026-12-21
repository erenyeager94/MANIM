# Hello World Animation

A small Python animation project created with Manim Community Edition.

This project takes the classic Hello World program and turns it into a simple visual animation with text effects, transitions, and decorative elements.

## Preview

The animation features a dark background, gradient typography, animated shapes, and smooth transitions.

## Features

- Animated Hello World text
- Gradient text styling
- Dark background
- Decorative geometric shapes
- Floating particle effects
- Smooth animation transitions

## Built With

- Python
- Manim Community Edition

## Getting Started

### Requirements

- Python 3.10 or newer
- Manim Community Edition

### Installation

Clone the repository:

```bash
git clone https://github.com/YOUR-USERNAME/manim-hello-world.git
```

Move into the project directory:

```bash
cd manim-hello-world
```

Install the dependencies:

```bash
pip install -r requirements.txt
```

## Running the Animation

To render the animation in low quality:

```bash
manim -pql main.py HelloWorld
```

For a high-quality render:

```bash
manim -pqh main.py HelloWorld
```

## Project Structure

```text
manim-hello-world/
├── main.py
├── README.md
├── requirements.txt
├── .gitignore
└── LICENSE
```

## Customization

You can modify the text, colours, animation timing, and visual elements directly in `main.py` to experiment with different animation styles.

## License

This project is available under the MIT License.