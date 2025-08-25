#!/usr/bin/env python3
import rospy
from geometry_msgs.msg import Twist
from turtlesim.msg import Pose
import math

current_pose = None

def pose_callback(msg):
    global current_pose
    current_pose = msg

def get_goal():
    try:
        x = float(input("Enter x goal (0.0–11.0): "))
        y = float(input("Enter y goal (0.0–11.0): "))
        return x, y
    except ValueError:
        print("Invalid input, please enter numbers.")
        return get_goal()

def distance(x1, y1, x2, y2):
    return math.hypot(x2 - x1, y2 - y1)

def angle_to_goal(x1, y1, x2, y2):
    return math.atan2(y2 - y1, x2 - x1)

def swim_to_goal():
    global current_pose

    rospy.init_node('swim_to_goal', anonymous=False)
    pub = rospy.Publisher('/turtle1/cmd_vel', Twist, queue_size=10)
    rospy.Subscriber('/turtle1/pose', Pose, pose_callback)
    rate = rospy.Rate(10)

    # wait until we have a pose
    while not rospy.is_shutdown() and current_pose is None:
        rospy.loginfo("Waiting for turtle pose...")
        rate.sleep()

    # control gains
    Kx = 1.5
    Kz = 6.0
    goal_tolerance = 0.5

    while not rospy.is_shutdown():
        x_goal, y_goal = get_goal()
        rospy.loginfo(f"New goal: x={x_goal:.2f}, y={y_goal:.2f}")

        while not rospy.is_shutdown():
            # compute errors
            dist_err = distance(current_pose.x, current_pose.y, x_goal, y_goal)
            heading_err = angle_to_goal(current_pose.x, current_pose.y, x_goal, y_goal) - current_pose.theta
            # normalize heading_err to [-pi, pi]
            heading_err = math.atan2(math.sin(heading_err), math.cos(heading_err))

            # check if arrived
            if dist_err < goal_tolerance:
                rospy.loginfo("Reached goal.")
                break

            # compute velocities
            vel_msg = Twist()
            vel_msg.linear.x = Kx * dist_err
            vel_msg.angular.z = Kz * heading_err

            pub.publish(vel_msg)
            rate.sleep()

        # stop turtle
        stop_msg = Twist()
        pub.publish(stop_msg)

        print("")  # blank line before next prompt

if __name__ == '__main__':
    try:
        swim_to_goal()
    except rospy.ROSInterruptException:
        pass
