#!/usr/bin/env python3

import rospy
from sr_robot_commander.sr_hand_commander import SrHandCommander

<!--Dod komandu rokai ieņemt pozu. Poza ar saliektiem pirkstiem-->
def poza():
    rospy.init_node('poza', anonymous=True)
    hand_commander = SrHandCommander(name="right_hand")

    joints_states = {'rh_FFJ1': 90, 'rh_FFJ2': 90, 'rh_FFJ3': 0, 'rh_FFJ4': -19.0,
                 'rh_MFJ1': 90, 'rh_MFJ2': 90, 'rh_MFJ3': 0, 'rh_MFJ4': 0.0,
                 'rh_RFJ1': 90, 'rh_RFJ2': 90, 'rh_RFJ3': 0, 'rh_RFJ4': -19.0,
                 'rh_LFJ1': 90, 'rh_LFJ2': 90, 'rh_LFJ3': 0, 'rh_LFJ4': -19.0, 'rh_LFJ5': 0.0,
                 'rh_THJ1': 40, 'rh_THJ2': 35, 'rh_THJ3': 0.0, 'rh_THJ4': 65, 'rh_THJ5': 15,
                 'rh_WRJ1': 0.0, 'rh_WRJ2': 0.0}

    hand_commander.move_to_joint_value_target(joints_states, wait=False, angle_degrees=True)

if __name__=='__main__':
    try:
        poza()
    except rospy.ROSInterruptException:
        pass
