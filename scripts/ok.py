#!/usr/bin/env python3

import rospy
from sr_robot_commander.sr_hand_commander import SrHandCommander

start = {"rh_THJ1": 0, "rh_THJ2": 0, "rh_THJ3": 0, "rh_THJ4": 0, "rh_THJ5": 0,
             "rh_FFJ1": 0, "rh_FFJ2": 0, "rh_FFJ3": 0, "rh_FFJ4": 0,
             "rh_MFJ1": 0, "rh_MFJ2": 0, "rh_MFJ3": 0, "rh_MFJ4": 0,
             "rh_RFJ1": 0, "rh_RFJ2": 0, "rh_RFJ3": 0, "rh_RFJ4": 0,
             "rh_LFJ1": 0, "rh_LFJ2": 0, "rh_LFJ3": 0, "rh_LFJ4": 0, "rh_LFJ5": 0,
             "rh_WRJ1": 0, "rh_WRJ2": 0}

ok = {"rh_THJ1":0.49590922616500155, "rh_THJ2":0.9539369781817744, "rh_THJ3":1.0472814520408313, "rh_THJ4":0.034738448376399056, "rh_THJ5":0.00020276867421209488,
        "rh_FFJ1":0.7509511337995267, "rh_FFJ2":0.8028258613828312, "rh_FFJ3":0.00010174512914229439, "rh_FFJ4":-8.259030310853177e-05,
        "rh_MFJ1":0.17450729335676574,"rh_MFJ2":1.5708042978511507, "rh_MFJ3":0.5934544865831075, "rh_MFJ4":-0.00019212392290235414, 
        "rh_RFJ1":-0.0004905808080293284, "rh_RFJ2":1.3615711173461502, "rh_RFJ3":0.7679896514869826, "rh_RFJ4":0.017636113112967422, 
        "rh_LFJ1":0.9934021719925656, "rh_LFJ2":0.680767092967816, "rh_LFJ3":0.20946101460530286, "rh_LFJ4":1.0139991168761133, "rh_LFJ5":-0.26359538713913455, 
        "rh_WRJ1":9.268014431462746e-05, "rh_WRJ2":-0.00010425170582806231}

locins = {"rh_THJ1": 1.2134, "rh_THJ2": 0.6979, "rh_THJ3": 0, "rh_THJ4": 0.9953, "rh_THJ5": -0.1901,
             "rh_FFJ1": 0, "rh_FFJ2": 1.1507, "rh_FFJ3": 0.6039, "rh_FFJ4": -0.1335,
             "rh_MFJ1": 0, "rh_MFJ2": 1.0955, "rh_MFJ3": 0.7043, "rh_MFJ4": 0.1841,
             "rh_RFJ1": 0, "rh_RFJ2": 1.0480, "rh_RFJ3": 0.7101, "rh_RFJ4": -0.2197,
             "rh_LFJ1": 0, "rh_LFJ2": 1.3618, "rh_LFJ3": 0.6227, "rh_LFJ4": -0.3259, "rh_LFJ5": 0,
             "rh_WRJ1": 0.4889, "rh_WRJ2": 0.1745}

trajektorija = [
        {
            'joint_angles':start,
            'interpolate_time': 3.0
        },
        {
            'joint_angles':locins,
            'interpolate_time': 1.0,
            'pause_time': 2.0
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






