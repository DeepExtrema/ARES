# ARES: Autonomous Robot Exploration with Sign-Based LiDAR Control

ARES is an experimental robotics project exploring **hand-sign control** for an autonomous, LiDAR-equipped mobile robot.

The core idea:  
Use a small vocabulary of **static hand gestures** to drive **high-level navigation commands** (e.g., STOP, GO, LEFT, RIGHT, FOLLOW, SCAN) while the robot builds and uses a **SLAM map** of its environment.

> Long-term goal: a **privacy-preserving**, sign-controlled exploration robot with a primarily **Rust-based** software stack.

---

## Project Overview

ARES combines three main components:

1. **Gesture Perception**
   - Start with camera-based hand gesture recognition to control the robot.
   - Six static gestures mapped to commands (e.g., palm → STOP, fist → GO, like/dislike → confirm/reverse, two-up variants → LEFT/RIGHT).
   - Early prototype uses transfer learning on a MobileNetV2-style model trained on a filtered subset of the **HaGRID** hand gesture dataset.

2. **LiDAR-Centric Control**
   - Target platform: mobile robot with **RPLIDAR A1** for 2D LiDAR sensing.
   - Future iterations move from camera-based control to **sign-based LiDAR control**, where gestures are inferred directly from LiDAR patterns in front of the robot.
   - This will require building a **custom LiDAR gesture dataset** and training a new model from scratch, specialized for LiDAR returns rather than images.

3. **Autonomous Exploration & SLAM**
   - Robot uses LiDAR data for **SLAM** and collision-aware navigation.
   - Hand signs act as **high-level intents** (STOP, FOLLOW ME, GO THERE, SCAN OBJECT) layered on top of autonomous exploration.

---

## Current Status

ARES is an **active work-in-progress**. So far:

- ✅ Implemented a **camera-based gesture recognizer** that can distinguish **6 hand gestures** and map them to robot-style commands.
- ✅ Integrated this recognizer with a **Raspberry Pi / Arduino-based robot** for early control experiments.
- 🚧 Designing the **ARES LiDAR interface**, where the same command set will be estimated from **LiDAR scans** instead of RGB frames.
- 🚧 Planning and prototyping a **Rust-first stack** for:
  - Low-level robot control and communication.
  - SLAM and LiDAR processing.
  - Future LiDAR-based gesture recognition.

APIs, modules, and folder structure are all subject to change as the project evolves.

---

## Tech Stack (Planned & Existing)

**Hardware**
- RPLIDAR A1 (2D LiDAR)
- Mobile robot chassis (DC motors, motor driver, power system)
- Raspberry Pi
- Arduino/microcontroller for motor control

**Software**
- **Rust** (primary language for future core system)
- Early prototypes in:
  - Python (ML experiments, dataset work, model training)
  - C++ / Arduino (low-level control, serial comms)

**ML / Perception**
- Initial camera-based prototype:
  - CNN-based hand gesture recognizer
  - Transfer learning on a **HaGRID** subset with 6 classes
- Future direction:
  - **From-scratch ML model** trained on a custom **LiDAR gesture dataset** for sign-based LiDAR control.

---

## Repository Layout (Subject to Change)

_This is a suggested high-level layout; actual structure may evolve._


```text
ARES/
├── prototypes/
│   ├── vision_gesture_control/     # Camera-based gesture recognizer + robot command mapping
│   └── lidar_experiments/          # Early LiDAR data capture + gesture exploration
├── rust/
│   ├── ares-core/                  # Core Rust crates (control, SLAM, messaging)
│   └── ares-cli/                   # Tools/utilities for debugging and dev
├── firmware/
│   └── arduino/                    # Motor control, serial protocol, etc.
├── docs/
│   ├── design_notes/               # High-level design, diagrams, roadmap
│   └── experiments/                # Logs of gesture/SLAM experiments
└── README.md
