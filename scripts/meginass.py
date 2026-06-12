#!/usr/bin/env python3

import rospy
from sr_robot_commander.sr_hand_commander import SrHandCommander
import numpy as np
import moveit_commander
import yaml
from moveit_msgs.msg import RobotTrajectory
from trajectory_msgs.msg import JointTrajectory, JointTrajectoryPoint

rospy.init_node("Radam", anonymous=True)

class Radam:
    def __init__(self):
        self.hand_commander = SrHandCommander(name='right_hand')
        self.yaml_dok = {}

    def _atvert_yaml(self):
        fin = '/root/cerams_sanaks/src/sr_control/config/zimes.yaml'
        self.yaml_dok = yaml.load(open(fin, encoding="utf-8"), Loader=yaml.FullLoader)

    def poza(self, grasp):
        tver = dict(zip(self.yaml_dok['locitavas'], self.yaml_dok['tverieni'][grasp]))
        self.hand_commander.move_to_joint_value_target_unsafe(tver, 2.0, True)
        rospy.sleep(1.0)

    def _traj_to_plan(self, traj):
        plan = RobotTrajectory()
        plan.joint_trajectory = traj
        return plan

    def kustam(self):
        self._atvert_yaml()
        self.poza("p")
        finger_commander = moveit_commander.MoveGroupCommander(name='rh_first_finger')

        cels = []

        limiti = {
                "rh_FFJ4": (-0.348, 0.348), 
                "rh_FFJ3": (-0.261, 1.57),
                "rh_FFJ2": (0.0, 1.57),
                "rh_FFJ1": (0.0, 1.57)
                }

        traj = JointTrajectory()
        traj.joint_names = ['rh_FFJ1', 'rh_FFJ2', 'rh_FFJ3', 'rh_FFJ4']
        traj.header.stamp = rospy.Time.now()

        laiks = 3.0
        for i in range (11):
            t = (i/10) * 2 * np.pi
            if t<np.pi:
                ffj3 = 0.3 - 0.3 * np.cos(t)
                ffj4 = - 0.2 * np.sin(t)
            else:
                ffj3 = 0.3 + 0.6 + 0.3 * np.cos(t)
                ffj4 =  - 0.2 * np.sin(t)

           
            pt = JointTrajectoryPoint()
            pt.positions = [0.0, 0.0, ffj3, ffj4]
            pt.velocities = [0.0, 0.0, 0.0, 0.0]
            pt.time_from_start = rospy.Duration(laiks * i/10 + 0.2)
            traj.points.append(pt)

        finger_commander.execute(
                finger_commander.retime_trajectory(
                    finger_commander.get_current_state(),
                    self._traj_to_plan(traj),
                    velocity_scaling_factor = 1.0
                    ),
                wait = True
                )
        finger_commander.stop()
        
        rospy.sleep(0.2)
        self.poza("atvert")

        '''
            cels.append({
                "rh_FFJ4": ffj4,
                "rh_FFJ3": ffj3,
                "rh_FFJ2": 0.0,
                "rh_FFJ1": 0.0
                })

        for wp in cels:
            for j, v in wp.items():
                lo, hi = limiti[j]
                wp[j] = max(lo, min(hi, v))

        for i, wp in enumerate(cels):
            finger_commander.set_joint_value_target(wp)
            success = finger_commander.go()
            finger_commander.stop()

            if not success:
                rospy.loginfo(f"nesanāca {i}. punkts, izlaižam")
                continue

            rospy.sleep(0.05)
            '''

        rospy.loginfo("beidzam")

if __name__ == "__main__":
    t=Radam()
    t.kustam()

