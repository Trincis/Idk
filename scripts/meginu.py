#!/usr/bin/env python3

import rospy
from sr_robot_commander.sr_hand_commander import SrHandCommander
import numpy as np
import moveit_commander
import yaml
from trajectory_msgs.msg import JointTrajectory, JointTrajectoryPoint

rospy.init_node("meginam", anonymous=True)

class Meginam:
    def __init__(self):
        self.hand_commander = SrHandCommander(name='right_hand')
        self.yaml_dok = {}

    def atvert_yaml(self):
        fin = '/root/cerams_sanaks/src/sr_control/config/zimes.yaml'
        self.yaml_dok = yaml.load(open(fin, encoding="utf-8"), Loader=yaml.FullLoader)
    
    def poza(self, grasp):
        tver = dict(zip(self.yaml_dok['locitavas'], self.yaml_dok['tverieni'][grasp]))
        self.hand_commander.move_to_joint_value_target_unsafe(tver, 2.0, True)
        rospy.sleep(3.0)

    def _traj_to_plan(self, traj):
        plan = RobotTrajectory()
        plan.joint_trajectory = traj
        return plan

    def smuks_d(self):
        #TODO kā rezultātu atgriež trajektoriju atbilstošu daktilās valodas "d"
        #kustība - aplis delnas locītavā
        traj = JointTrajectory()
        traj.joint_names = ['rh_WRJ1', 'rh_WRJ2']
        traj.header.stamp = rospy.Time.now()
        traj.points = []

        curr = list(self.yaml_dok['tverieni']["n"])
        
        laiks = 2.0
        
        for i in range(11):
            t = (i/10) * 2 * np.pi
            pt = JointTrajectoryPoint()
            pt.positions = [
                float(0.3 * np.cos(t)),
                float(0.15 * np.sin(t))
            ]
            
            pt.velocities = [0.0] * len(pt.positions) #visām locītavām piešķir 0].0 paātrinājumu (?)
            pt.time_from_start = rospy.Duration(laiks * i/10 + 0.1)

            traj.points.append(pt)

        return traj

    def run(self):
        self.atvert_yaml()
        
        print("sākam")
        self.poza("n")

        print(self.hand_commander._move_group_commander.get_name())
        print(self.hand_commander._move_group_commander.get_joints())

        print("nu būs ballīte")
        traj = self.smuks_d() #izveido d trajektoriju

        self.hand_commander.run_joint_trajectory(traj) #izpilda d trajektoriju
        rospy.sleep(2.5)
            
        print("Piebeidzu d")

if __name__=="__main__":
    t = Meginam()
    t.run()
