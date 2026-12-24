# Voxel 3D Engine Prototype (Python)

A custom 3D voxel engine prototype built from scratch in Python using `pygame`. This project serves as a learning sandbox for 3D projection mathematics, rendering pipelines, and world generation before porting the architecture to Rust (`winit` + `wgpu`).

## Features (Planned & In Progress)
- Custom 3D-to-2D perspective projection from scratch
- Modular architecture separating game loop, world logic, rendering, and UI
- Free-flying camera controls (`WASD` + mouse)
- Cubic chunks (`16x16x16`) and multi-noise terrain generation

## Project Structure
```text
.
├── main.py      # Entry point, window creation, and main game loop
├── game.py      # World state, 3D coordinates, math, and camera logic
├── render.py    # 3D-to-2D projection and frame rendering
├── menu.py      # Start menu and pause screen UI
└── README.md    # Project documentation
```

## Prerequisites & Libraries
- **Python 3.10+**
- **Pygame** (used for window management, input handling, and 2D drawing primitives)
- Built-in modules: `math`, `time`

## Setup & Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/kirillovsfmly-blip/first3d.git
   cd first3d
   ```

2. **Create and activate a virtual environment:**
   * **Windows (PowerShell):**
     ```powershell
     python -m venv .venv
     .venv\Scripts\Activate.ps1
     ```
   * **Linux / macOS:**
     ```bash
     python3 -m venv .venv
     source .venv/bin/activate
     ```

3. **Install dependencies:**
   ```bash
   pip install pygame
   ```

4. **Run the project:**
   ```bash
   python main.py
   ```
