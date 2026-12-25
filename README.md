# Ralphy Boy: IESL RoboGames 2024

A Webots controller for IESL RoboGames 2024, University Category. An e-puck robot finds its way through a maze by following the wall on its right, and stops when its camera sees the green wall.

![Maze world in Webots](docs/arena.jpg)

## How it works

The controller reads three of the e-puck's proximity sensors on every step:

| Situation | Action |
|---|---|
| Wall ahead | Turn left on the spot |
| Wall on the right | Drive forward |
| No wall on the right | Curve right to find it again |
| Too close at the front-right corner | Steer left, away from the wall |

When a wall blocks the way, the robot also checks the camera image for green. If it finds any, it stops and ends the run.

## Running it

1. Install [Webots R2023b](https://cyberbotics.com) and Python 3. No other packages are needed.
2. Open `worlds/RoboGames 2024 University Category(Ralphy Boy).wbt`.
3. Press play.

## Repository layout

| Path | Contents |
|---|---|
| `controllers/py_controller/` | The robot controller |
| `worlds/` | The maze world |

## Author

Nimesh Muthunayaka
