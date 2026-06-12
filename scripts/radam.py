#!/usr/bin/env python3

import rospy
import numpy as np
from sr_robot_commander.sr_hand_commander import SrHandCommander
import yaml
import moveit_commander

rospy.init_node("radam", anonymous=True)

class Radisim:
    def __init__(self):
        self.hand_commander = SrHandCommander(name="right_hand")
        self.yaml_dok = {}

    def atver_yaml(self):
        fin = '/root/cerams_sanaks/src/sr_control/config/zimes.yaml'
        self.yaml_dok = yaml.load(open(fin, encoding="utf-8"), Loader = yaml.FullLoader)

    def radpir(self):
        p = dict(zip(self.yaml_dok['locitavas'], self.yaml_dok['tverieni']['p']))
        self.hand_commander.move_to_joint_value_target(p)

    def zimejam(self):
        finger_commander = moveit_commander.MoveGroupCommander("rh_first_finger")
        finger_commander.set_start_state_to_current_state()

        cels = []

        for t in np.linspace(0, 2 * np.pi, 17):
            if t<np.pi:
                ffj4 = np.cos(t)
                ffj3 = np.sin(t)
            else:
                ffj4 = np.cos(t)
                ffj3 = np.sin(t)

            cels.append({
                "rh_FFJ4": ffj4,
                "rh_FFJ3": ffj3,
                "rh_FFJ2": 0.0,
                "rh_FFJ1": 0.0
            })

            limiti = {
                    'rh_FFJ4': (-0.348, 0.348),
                    'rh_FFJ3': (-0.261, 1.57),
                    'rh_FFJ2': (0, 1.57),
                    'rh_FFJ1': (0, 1.57)
                    }

            
            for wp in cels: #iziet cauri katram ceļa punktam
                for j, v in wp.items(): #iziet cauri katrai locītavai un tās vērtībai punktos
                    wp[j] = max(limiti[j][0], min(limiti[j][1], v)) #notur vērtības locītavu ierobežojumos
            


            for i, wp in enumerate(cels, 1): #numurē ceļa punktus (ērtāk saprast kļūdas paziņojumus)
                finger_commander.set_joint_value_target(wp)
                ir = finger_commander.go()

                if not ir:
                    rospy.logwarn(f"nesanāca {i}., izlaižam")

                rospy.sleep(0.05)



    def run(self):
        self.atver_yaml()
        self.radpir()
        
        print("sākam")
        self.zimejam()
        print("beidzam")

if __name__=="__main__":
    t=Radisim()
    t.run()
