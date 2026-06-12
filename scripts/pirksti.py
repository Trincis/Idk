#!/usr/bin/env python3

import rospy
from std_msgs.msg import Float64
import math

<!--pirmais mēģinājums kurstināt pirkstus. Komanda tiek padota ar for cikla palīdzību-->
def maj():
    rospy.init_node('maj', anonymous = True)

	#plaukstas locītava
    wrj1 = rospy.Publisher('/sh_rh_wrj1_position_controller/command', Float64, queue_size=10) #augšā, lejā
    wrj2 = rospy.Publisher('/sh_rh_wrj2_position_controller/command', Float64, queue_size=10) #labi, kreisi

    wr = [wrj1, wrj2]

	#Pirkstu locītavas

	#rādītājs
    ffj0 = rospy.Publisher('/sh_rh_ffj0_position_controller/command', Float64, queue_size=10) #divas tālākās locītavas
    ffj3 = rospy.Publisher('/sh_rh_ffj3_position_controller/command', Float64, queue_size=10) #tuvākā loicītava
    ffj4 = rospy.Publisher('/sh_rh_ffj4_position_controller/command',Float64, queue_size=10) #abdukcija, addukcija

    ff = [ffj0, ffj3]

	#vidējais
    mfj0 = rospy.Publisher('/sh_rh_mfj0_position_controller/command', Float64, queue_size=10) #divas tālākās locītavas
    mfj3 = rospy.Publisher('/sh_rh_mfj3_position_controller/command', Float64, queue_size=10) #tuvākā loicītava
    mfj4 = rospy.Publisher('/sh_rh_mfj4_position_controller/command', Float64, queue_size=10) #abdukcija, addukcija

    mf = [mfj0, mfj3]

	#zeltnesis
    rfj0 = rospy.Publisher('/sh_rh_rfj0_position_controller/command', Float64, queue_size=10) #divas tālākās locītavas
    rfj3 = rospy.Publisher('/sh_rh_rfj3_position_controller/command', Float64, queue_size=10) #tuvākā loicītava
    rfj4 = rospy.Publisher('/sh_rh_rfj4_position_controller/command', Float64, queue_size=10) #abdukcija, addukcija

    rf = [rfj0, rfj3]

	#mazais
    lfj0 = rospy.Publisher('/sh_rh_lfj0_position_controller/command', Float64, queue_size=10) #divas tālākās locītavas
    lfj3 = rospy.Publisher('/sh_rh_lfj3_position_controller/command', Float64, queue_size=10) #tuvākā loicītava
    lfj4 = rospy.Publisher('/sh_rh_lfj4_position_controller/command', Float64, queue_size=10) #abdukcija, addukcija
    lfj5 = rospy.Publisher('/sh_rh_lfj5_position_controller/command', Float64, queue_size=10) #saskarei ar īkšķi

    lf = [lfj0, lfj3]

	#īkšķis
    thj1 = rospy.Publisher('/sh_rh_thj1_position_controller/command', Float64, queue_size=10)
    thj2 = rospy.Publisher('/sh_rh_thj2_position_controller/command', Float64, queue_size=10)
    thj3 = rospy.Publisher('/sh_rh_thj3_position_controller/command', Float64, queue_size=10)
    thj4 = rospy.Publisher('/sh_rh_thj4_position_controller/command', Float64, queue_size=10)
    thj5 = rospy.Publisher('/sh_rh_thj5_position_controller/command', Float64, queue_size=10)

    th = [thj1, thj2, thj3, thj4]


    pirksti =[th, ff, mf, rf, lf]
   
    rate = rospy.Rate(100)

    while not rospy.is_shutdown():

        for x in pirksti:
            for i in range (0, 314):
                position = math.sin(i/100)
                for y in x:
                    y.publish(position)
                    rate.sleep()
        pirksti.reverse()

        rate.sleep()

if __name__=='__main__':
    try:
        maj()
    except rospy.ROSInterruptException:
        pass
