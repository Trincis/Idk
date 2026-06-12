#!/usr/bin/env python3

import rospy
from sr_robot_commander.sr_hand_commander import SrHandCommander

<!--Loka katru pirkstu atsevišķi izmantojot trajektoriju-->
start = {"rh_THJ1": 0, "rh_THJ2": 0, "rh_THJ3": 0, "rh_THJ4": 0, "rh_THJ5": 0,
             "rh_FFJ1": 0, "rh_FFJ2": 0, "rh_FFJ3": 0, "rh_FFJ4": 0,
             "rh_MFJ1": 0, "rh_MFJ2": 0, "rh_MFJ3": 0, "rh_MFJ4": 0,
             "rh_RFJ1": 0, "rh_RFJ2": 0, "rh_RFJ3": 0, "rh_RFJ4": 0,
             "rh_LFJ1": 0, "rh_LFJ2": 0, "rh_LFJ3": 0, "rh_LFJ4": 0, "rh_LFJ5": 0,
             "rh_WRJ1": 0, "rh_WRJ2": 0}

# flex first finger
flex_ff = {"rh_FFJ1": 1.5707, "rh_FFJ2": 1.5707, "rh_FFJ3": 1.5707, "rh_FFJ4": 0}
# extend first finger
ext_ff = {"rh_FFJ1": 0, "rh_FFJ2": 0, "rh_FFJ3": 0, "rh_FFJ4": 0}

flex_mf = {"rh_MFJ1": 1.5707, "rh_MFJ2": 1.5707, "rh_MFJ3": 1.5707, "rh_MFJ4": 0}
ext_mf = {"rh_MFJ1": 0, "rh_MFJ2": 0, "rh_MFJ3": 0, "rh_MFJ4": 0}

flex_rf = {"rh_RFJ1": 1.5707, "rh_RFJ2": 1.5707, "rh_RFJ3": 1.5707, "rh_RFJ4": 0}
ext_rf = {"rh_RFJ1": 0, "rh_RFJ2": 0, "rh_RFJ3": 0, "rh_RFJ4": 0}

flex_lf = {"rh_LFJ1": 1.5707, "rh_LFJ2": 1.5707, "rh_LFJ3": 1.5707, "rh_LFJ4": 0, "rh_LFJ5": 0}
ext_lf = {"rh_LFJ1": 0, "rh_LFJ2": 0, "rh_LFJ3": 0, "rh_LFJ4": 0, "rh_LFJ5": 0}

flex_th = {"rh_THJ1": 1.5707, "rh_THJ2": 0.6977, "rh_THJ3": 0.2087, "rh_THJ4": 0, "rh_THJ5": 0}
ext_th = {"rh_THJ1": 0, "rh_THJ2": 0, "rh_THJ3": 0, "rh_THJ4": 0, "rh_THJ5": 0}

trajektorija = [
        {
            'joint_angles':start,
            'interpolate_time': 3.0
        },
        {
            'joint_angles': flex_th,
            'interpolate_time': 1.0,
            'pause_time': 0.5
        },
        {
            'joint_angles': ext_th,
            'interpolate_time': 1.0,
            'pause_time': 1
        },
        {
            'joint_angles': flex_ff,
            'interpolate_time': 1.0,
            'pause_time': 0.5
        },
        {
            'joint_angles': ext_ff,
            'interpolate_time': 1.0,
            'pause_time': 1
        },
        {
            'joint_angles': flex_mf,
            'interpolate_time': 1.0,
            'pause_time': 0.5
        },
        {
            'joint_angles': ext_mf,
            'interpolate_time': 1.0,
            'pause_time': 1
        },
        {
            'joint_angles': flex_rf,
            'interpolate_time': 1.0,
            'pause_time': 0.5
        },
        {
            'joint_angles': ext_rf,
            'interpolate_time': 1.0,
            'pause_time': 1
        },
        {
            'joint_angles': flex_lf,
            'interpolate_time': 1.0,
            'pause_time': 0.5
        },
        {
            'joint_angles': ext_lf,
            'interpolate_time': 1.0,
            'pause_time': 1
        }
    ]

def lokam():
    rospy.init_node("lokam", anonymous=True)
    hand_commander = SrHandCommander(name="right_hand")
    
    hand_commander.run_named_trajectory(trajektorija)    


if __name__=="__main__":
    try:
        lokam()
    except rospy.ROSInterruptException:
        pass






