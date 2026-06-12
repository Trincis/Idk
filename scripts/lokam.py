#!/usr/bin/env python3


<!--Loka pirkstus ar plānošanas grupu palīdzību-->
import rospy
from sr_robot_commander.sr_hand_commander import SrHandCommander

#atvērta roka
start = {"rh_THJ1": 0, "rh_THJ2": 0, "rh_THJ3": 0, "rh_THJ4": 0, "rh_THJ5": 0,
             "rh_FFJ1": 0, "rh_FFJ2": 0, "rh_FFJ3": 0, "rh_FFJ4": 0,
             "rh_MFJ1": 0, "rh_MFJ2": 0, "rh_MFJ3": 0, "rh_MFJ4": 0,
             "rh_RFJ1": 0, "rh_RFJ2": 0, "rh_RFJ3": 0, "rh_RFJ4": 0,
             "rh_LFJ1": 0, "rh_LFJ2": 0, "rh_LFJ3": 0, "rh_LFJ4": 0, "rh_LFJ5": 0,
             "rh_WRJ1": 0, "rh_WRJ2": 0}

# flex first finger
flex_ff = {"rh_FFJ1": 90, "rh_FFJ2": 90, "rh_FFJ3": 90, "rh_FFJ4": 0}
# extend first finger
ext_ff = {"rh_FFJ1": 0, "rh_FFJ2": 0, "rh_FFJ3": 0, "rh_FFJ4": 0}

flex_mf = {"rh_MFJ1": 90, "rh_MFJ2": 90, "rh_MFJ3": 90, "rh_MFJ4": 0}
ext_mf = {"rh_MFJ1": 0, "rh_MFJ2": 0, "rh_MFJ3": 0, "rh_MFJ4": 0}

flex_rf = {"rh_RFJ1": 90, "rh_RFJ2": 90, "rh_RFJ3": 90, "rh_RFJ4": 0}
ext_rf = {"rh_RFJ1": 0, "rh_RFJ2": 0, "rh_RFJ3": 0, "rh_RFJ4": 0}

flex_lf = {"rh_LFJ1": 90, "rh_LFJ2": 90, "rh_LFJ3": 90, "rh_LFJ4": 0, "rh_LFJ5": 0}
ext_lf = {"rh_LFJ1": 0, "rh_LFJ2": 0, "rh_LFJ3": 0, "rh_LFJ4": 0, "rh_LFJ5": 0}

flex_th = {"rh_THJ1": 90, "rh_THJ2": 40, "rh_THJ3": 12, "rh_THJ4": 0, "rh_THJ5": 0}
ext_th = {"rh_THJ1": 0, "rh_THJ2": 0, "rh_THJ3": 0, "rh_THJ4": 0, "rh_THJ5": 0}

#gala pozu secības saraksts
kustas = [flex_th, ext_th, flex_ff, ext_ff, flex_mf, ext_mf, flex_rf, ext_rf, flex_lf, ext_lf]

def lokam():
    rospy.init_node("lokam", anonymous=True)
    hand_commander = SrHandCommander(name="right_hand")
    
    hand_commander.move_to_joint_value_target_unsafe(start, 1.0, True, angle_degrees=True)

    for x in kustas:
        hand_commander.move_to_joint_value_target_unsafe(x, 2.0, True, angle_degrees=True)
        rospy.sleep(1.0)

if __name__=="__main__":
    try:
        lokam()
    except rospy.ROSInterruptException:
        pass






