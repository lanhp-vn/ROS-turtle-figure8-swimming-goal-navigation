# ROS Turtle Figure-8 Swimming and Goal Navigation

This project implements ROS nodes for controlling a turtle simulator, specifically creating nodes that make the turtle swim in a figure-8 pattern and navigate to specified goal positions.

## Environment Setup

This project was implemented using VMware Workstation with Ubuntu and ROS installed. The implementation requires:

- Ubuntu Linux (tested on VMware)
- ROS (Robot Operating System)
- Python 3
- turtlesim package

## Installation and Setup

See: https://github.com/lanhp-vn/ROS-turtlesim-teleoperation

## Usage

### Starting the Turtle Simulator
In a new terminal, start the ROS master and turtle simulator:
```bash
roscore &
rosrun turtlesim turtlesim_node
```

### Running the Nodes

#### 1. Figure-8 Swimming Node
To make the turtle swim in a figure-8 pattern:
```bash
rosrun autoturtle swim_node.py
```

**Functionality:**
- Creates continuous figure-8 motion using alternating circular movements
- Uses constant linear velocity (1.8 m/s) and angular velocity (1.5 rad/s)
- Performs two consecutive loops with opposite rotation directions
- Maintains consistent pattern without deviation

#### 2. Goal-Seeking Navigation Node
To make the turtle navigate to user-specified goals:
```bash
rosrun autoturtle swim_to_goal.py
```

**Functionality:**
- Prompts user for target coordinates (x_goal, y_goal)
- Implements proportional control for smooth navigation
- Calculates distance and angular errors to goal
- Uses control gains (Kx=1.5, Kz=6.0) for optimal performance
- Stops when within 0.5 units of the goal
- Continuously requests new goals after reaching current target

#### 3. Manual Teleop Node
For manual turtle control:
```bash
rosrun autoturtle my_teleop_node.py
```

**Controls:**
- `w` - Move forward
- `s` - Move backward  
- `a` - Turn left
- `d` - Turn right
- `q` - Quit

## Implementation Details

### swim_node.py
- **Algorithm:** Creates figure-8 by executing two circular motions with opposite angular velocities
- **Parameters:**
  - Linear speed: 1.8 m/s
  - Angular speed: ±1.5 rad/s
  - Loop duration: 2π/ω seconds per circle
- **Topics:** Publishes to `/turtle1/cmd_vel`

### swim_to_goal.py  
- **Algorithm:** Proportional controller with distance and heading error feedback
- **Control Law:**
  - Linear velocity = Kx × distance_error
  - Angular velocity = Kz × heading_error
- **Error Calculations:**
  - Distance error: Euclidean distance to goal
  - Heading error: Normalized angle difference (atan2 method)
- **Topics:** 
  - Subscribes to `/turtle1/pose`
  - Publishes to `/turtle1/cmd_vel`

### my_teleop_node.py
- **Interface:** Uses curses library for non-blocking keyboard input
- **Real-time:** Immediate response to key presses
- **Cleanup:** Proper curses termination on exit