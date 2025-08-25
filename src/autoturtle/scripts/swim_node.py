#!/usr/bin/env python3

import rospy
import math
from geometry_msgs.msg import Twist

def main():
    # Initialize ROS node and publisher
    rospy.init_node('swim_node', anonymous=False)
    pub = rospy.Publisher('/turtle1/cmd_vel', Twist, queue_size=10)
    rate = rospy.Rate(10)  # 10 Hz

    # Define velocity message and constants
    vel_msg = Twist()
    linear_speed = 1.8      # Constant linear speed (m/s)
    angular_speed = 1.5     # Constant angular speed magnitude (rad/s)
    loop_duration = 2 * math.pi / angular_speed  # Exact time for a full circle (s)
    cycle_count = 0

    # Main loop
    while not rospy.is_shutdown():
        cycle_count += 1
        rospy.loginfo("Publishing: #cycle: %.0f linear=%.2f angular=%.2f", 
                      cycle_count, vel_msg.linear.x, vel_msg.angular.z)
        
        # Perform two loops to complete the 8 cycle
        for i in range(2):  # 0: turn left, 1: turn right
            vel_msg.linear.x = linear_speed
            vel_msg.angular.z = (-1)**i * angular_speed  # Alternate direction
            
            start_time = rospy.Time.now().to_sec()
            while rospy.Time.now().to_sec() - start_time < loop_duration:
                pub.publish(vel_msg)
                rate.sleep()

if __name__ == '__main__':
    try:
        main()
    except rospy.ROSInterruptException:
        pass