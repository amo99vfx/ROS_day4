# Differential Drive Robot Simulator (ROS 2)

A simple **ROS 2 Differential Drive Robot Simulator** implemented in Python with a custom URDF model. The simulator subscribes to velocity commands (`/cmd_vel`), computes differential drive kinematics, and publishes robot odometry, joint states, and TF transforms for visualization in RViz.

## Features

* 🚗 Differential drive robot kinematics
* 📡 Subscribes to `/cmd_vel` (`geometry_msgs/Twist`)
* 📍 Publishes `/odom` (`nav_msgs/Odometry`)
* 🔄 Broadcasts `odom → base_footprint` TF transform
* ⚙️ Publishes wheel joint states (`/joint_states`)
* 🤖 Custom URDF model of a mobile robot
* ⏱️ Configurable publish rate and command timeout
* 🛑 Automatic stop when no command is received

---

## Robot Model

The robot consists of:

* Rectangular mobile base
* Two driven wheels
* One front caster wheel
* `base_footprint` and `base_link` frames
* Realistic inertial, collision, and visual properties

### Robot Dimensions

| Component           | Value                |
| ------------------- | -------------------- |
| Base Size           | 0.42 × 0.28 × 0.12 m |
| Wheel Radius        | 0.05 m               |
| Wheel Separation    | 0.32 m               |
| Front Caster Radius | 0.025 m              |

---

## ROS Topics

### Subscribed Topics

| Topic      | Type                  | Description                          |
| ---------- | --------------------- | ------------------------------------ |
| `/cmd_vel` | `geometry_msgs/Twist` | Linear and angular velocity commands |

### Published Topics

| Topic           | Type                     | Description                               |
| --------------- | ------------------------ | ----------------------------------------- |
| `/odom`         | `nav_msgs/Odometry`      | Robot odometry                            |
| `/joint_states` | `sensor_msgs/JointState` | Wheel joint positions                     |
| `/tf`           | TF2                      | Robot transform (`odom → base_footprint`) |

---

## Parameters

| Parameter          | Default | Description                              |
| ------------------ | ------- | ---------------------------------------- |
| `wheel_radius`     | `0.05`  | Radius of each drive wheel               |
| `wheel_separation` | `0.32`  | Distance between wheels                  |
| `publish_rate`     | `30.0`  | Update frequency (Hz)                    |
| `cmd_vel_timeout`  | `1.5`   | Time before robot stops without commands |

---

## How It Works

The simulator performs the following steps:

1. Receives velocity commands from `/cmd_vel`.
2. Computes differential drive motion using standard kinematic equations.
3. Updates:

   * Robot position `(x, y)`
   * Heading `(θ)`
   * Left wheel rotation
   * Right wheel rotation
4. Publishes:

   * Odometry
   * Joint states
   * TF transforms

If no velocity command is received for the configured timeout period, the robot automatically stops.

---

## Project Structure

```
project/
│
├── diff_drive_sim.py        # Differential drive simulator node
├── simple_mobile_robot.urdf # Robot model
├── launch/
│   └── ...
├── package.xml
├── setup.py
└── README.md
```

---

## Running the Simulator

Build the workspace:

```bash
colcon build
```

Source the workspace:

```bash
source install/setup.bash
```

Run the simulator:

```bash
ros2 run <package_name> diff_drive_sim
```

Publish a velocity command:

```bash
ros2 topic pub /cmd_vel geometry_msgs/msg/Twist \
"{linear: {x: 0.5}, angular: {z: 0.3}}"
```

View the published topics:

```bash
ros2 topic list
```

Monitor odometry:

```bash
ros2 topic echo /odom
```

---

## Kinematic Model

The simulator uses the standard differential drive equations:

Linear velocity:

```
v = (v_r + v_l) / 2
```

Angular velocity:

```
ω = (v_r - v_l) / L
```

Wheel angular velocities:

```
ω_left  = (v - ωL/2) / r
ω_right = (v + ωL/2) / r
```

where:

* `r` = wheel radius
* `L` = wheel separation

---

## Dependencies

* ROS 2
* rclpy
* geometry_msgs
* nav_msgs
* sensor_msgs
* tf2_ros

---

## Future Improvements

* PID wheel controller
* Gazebo integration
* IMU simulation
* Laser scanner support
* RViz launch configuration
* SLAM integration
* Navigation2 (Nav2) compatibility
* Wheel slip and noise simulation
