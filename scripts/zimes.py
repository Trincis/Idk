#!/usr/bin/env python3

#Zīmju valodas žestu veikšana
import rospy
from std_msgs.msg import Header
from sr_robot_commander.sr_hand_commander import SrHandCommander
import yaml
from trajectory_msgs.msg import JointTrajectory, JointTrajectoryPoint
import moveit_commander 
import numpy as np
from geometry_msgs.msg import Pose
from copy import deepcopy
from moveit_msgs.msg import RobotTrajectory

rospy.init_node("zimes", anonymous=True)

class Tveriens:
#konstruktors
    def __init__(self):
        self.hand_commander = SrHandCommander(name='right_hand')
        self.grasp_yaml = {}

    def _open_yaml(self):
        tverieni = '/root/cerams_sanaks/src/sr_control/config/zimes.yaml'

        with open(tverieni, encoding="utf-8") as config_file:
            self.grasp_yaml = yaml.load(config_file, Loader=yaml.FullLoader)

    """
    metode run(self)
     galvenā f-cija?
     ielasa lietotāja ievadītos simbolus un izpilda tos uz rokas daktilā valodā
    """
    def run(self):
        self._open_yaml()

        straj = self.S_forma()

        self.pozas_izpilde("atvert")
        
        ok = 1
        
        while ok:
            l = input("ievadiet frāzi: ")
            l = l.lower()
        
            for c in l:
                rospy.loginfo(f"Burts {c} sākts")
                if c in ('a', 'b', 'c', 'e', 'f', 'g', 'h', 'i', 'l', 'm', 'n', 'o', 'p', 'u', 'v', 'z'):
                    self.pozas_izpilde(c)
                    rospy.sleep(1.0)
                    self.pozas_izpilde("atvert")
                    rospy.sleep(0.5)
                elif c in ('ā', 'č', 'd', 'ē', 'ģ', 'ī', 'j', 'k' ,'ķ', 'ļ', 'ņ', 'r', 's', 'š', 't', 'ū', 'ž'):
                    if c == 's':
                        self.pozas_izpilde("p")
                        rospy.sleep(0.2)
                        self.S_izpilde(straj)
                        rospy.sleep(0.1)
                    else:
                        self.kust_izpilde(c)
                        if c == 'r':
                            self.pozas_izpilde("rr")

                    self.pozas_izpilde("atvert")
                    rospy.sleep(0.5)
                else:
                    rospy.sleep(0.5)
            ko = input("1 - atkārtot, 0 - beigt: ")
            ok = int(ko)
            
    """
    metode pozas_izpilde(self, grasp)
     nosūta komandu rokai sasniegt dotos locītavu mērķus
    """
    def pozas_izpilde(self, grasp):
        tver = dict(zip(self.grasp_yaml['locitavas'], self.grasp_yaml['tverieni'][grasp]))
        self.hand_commander.move_to_joint_value_target_unsafe(tver, True, 1.0)
        

    def kust_izpilde(self, kust):
        trajektorija = JointTrajectory()

        trajektorija.header = Header()
        trajektorija.header.stamp = rospy.Time.now()

        trajektorija.joint_names = self.grasp_yaml['locitavas']

        trajektorija.points = []
#katram punktam, kas definēts zimes.yaml zem attiecīgā burta trajektorijas
#izveido trajektorijas punktu
        for pts in self.grasp_yaml['kustibas'][kust]:
            tp = JointTrajectoryPoint()
            if 'pose' in pts: #ja pilna pieraksta poza
                tp.positions = list(self.grasp_yaml['tverieni'][pts['pose']])
            else:
                base = list(trajektorija.points[-1].positions) #jaunās trajektorijas sākuma punkts
                for loc, vert in pts['ppose'].items(): #ievieto mainītās locītavu vērtības
                    idx = self.grasp_yaml['locitavas'].index(loc) #atrod locītavas indeksu, lai var ievietot pozīciju pareizajā vietā
                    base[idx] = vert 
                tp.positions = base
            tp.velocities = [0.0] * len(self.grasp_yaml['locitavas'])
            tp.accelerations = [0.0] * len(self.grasp_yaml['locitavas'])
            tp.time_from_start = rospy.Duration(pts['time'])
            trajektorija.points.append(tp)

        self.hand_commander.run_joint_trajectory(trajektorija)

        rospy.sleep(0.5)

    def S_forma(self):
        '''
        S formas punktu plānošana. ffj3 fleksija, ekstensija proks. locītavā, ffj4 abdukcija, addukcija
        Kā rezultātu atgriež S formas trajektoriju
        '''
        traj = JointTrajectory()
        traj.joint_names = ['rh_FFJ1', 'rh_FFJ2','rh_FFJ3','rh_FFJ4']
        traj.header.stamp = rospy.Time.now()

        laiks = 3.0
        for i in range(11):
            t = (i/10) * 2 * np.pi
            if t<np.pi:
                ffj3 = 0.3 - 0.3 * np.cos(t)
                ffj4 = - 0.3 * np.sin(t)
            else:
                ffj3 = 0.3 + 0.6 + 0.3 * np.cos(t)
                ffj4 = - 0.3 * np.sin(t)
            
            pt = JointTrajectoryPoint()
            pt.positions = [0.0, 0.0, ffj3, ffj4]
            pt.velocities = [0.0, 0.0, 0.0, 0.0]
            pt.time_from_start = rospy.Duration(laiks * i/10) #+0.1 lai ir laiks doties uz pirmo pozīciju (lai nav control abotrted)
            traj.points.append(pt)

        return traj

    def _traj_to_plan(self, traj):
        plan = RobotTrajectory()
        plan.joint_trajectory = traj
        return plan

    def S_izpilde(self, traj):
        traj.header.stamp = rospy.Time.now()

        retimed = self.hand_commander._move_group_commander.retime_trajectory(
                    self.hand_commander._move_group_commander.get_current_state(),
                    self._traj_to_plan(traj),
                    velocity_scaling_factor = 1.0
                    )

        self.hand_commander.run_joint_trajectory(retimed.joint_trajectory)
        rospy.sleep(0.5)

if __name__=="__main__":
    t=Tveriens()
    t.run()
