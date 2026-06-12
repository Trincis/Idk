#!/usr/bin/env python3

#rokai jāsasniedz pringles bundža. roka aizsniedzas par tālu, jāhardcodo plaukstas - end effector attāluma starpība
import rospy
import tf2_ros
from sr_robot_commander.sr_arm_commander import SrArmCommander
from sr_robot_commander.sr_hand_commander import SrHandCommander
from gazebo_msgs.srv import GetModelState
from geometry_msgs.msg import PoseStamped   
import math
import yaml
from moveit_commander import PlanningSceneInterface
from tf.transformations import quaternion_from_euler
import yaml
from gazebo_ros_link_attacher.srv import Attach, AttachRequest

rospy.init_node("sasniegt", anonymous=True)


print("gaida pakalpojumus")
rospy.wait_for_service('/link_attacher_node/attach')
rospy.wait_for_service('/link_attacher_node/detach')
print("sagadīja")
attachs = rospy.ServiceProxy('/link_attacher_node/attach', Attach)
detachs = rospy.ServiceProxy('/link_attacher_node/detach', Attach)

def pielip():
    req = AttachRequest()
    req.model_name_1 = "ur10esrh"
    req.link_name_1 = "lh_mfknuckle"
    req.model_name_2 = "pringles_can"
    req.link_name_2 = "link"
    attachs(req)

def atlip():
    req = AttachRequest()
    req.model_name_1 = "ur10esrh"
    req.link_name_1 = "lh_mfknuckle"
    req.model_name_2 = "pringles_can"
    req.link_name_2 = "link"
    detachs(req)

cels = '/root/cerams_sanaks/src/sr_control/config/pringliem.yaml'
with open(cels, encoding="utf-8") as fin:
    tverieni = yaml.load(fin, Loader = yaml.FullLoader)

#tverienu izpilde
def tveram(nosauk):
    locitavas = dict(zip(tverieni['joint_names'], tverieni['tverieni'][nosauk])) #saliek vārdnīcā sarakstu joint_names un tverieni vērtības. joint_names kā atslēgas
    hand_commander.move_to_joint_value_target_unsafe(locitavas, 2.0, True)

arm_commander = SrArmCommander(name="left_arm", set_ground=True)
hand_commander = SrHandCommander(name="left_hand", prefix="lh")

scene = PlanningSceneInterface()

human = PoseStamped()
human.header.frame_id = "world"
human.pose.position.x = -0.72
human.pose.position.y = 0.75
human.pose.position.z = 0.89

scene.add_box("human", human, size=(0.75, 0.75, 1.75))

stand = PoseStamped()
stand.header.frame_id = "world"
stand.pose.position.x = -0.1
stand.pose.position.y = 1.39
stand.pose.position.z = 0.35

#scene.add_box("stand_small_1", stand, size=(0.7, 0.56, 0.7))

table = PoseStamped()
table.header.frame_id = "world"
table.pose.position.x = 0.713196
table.pose.position.y = 0.75
table.pose.position.z = 0.374

scene.add_box("folding_table", table, size=(0.74, 1.8, 0.74))

rospy.wait_for_service('/gazebo/get_model_state')
get_state = rospy.ServiceProxy('/gazebo/get_model_state', GetModelState)
resp = get_state(model_name='pringles_can', relative_entity_name='world')
target_pose = resp.pose

resp_table = get_state(model_name='folding_table', relative_entity_name='world')

tf_buff = tf2_ros.Buffer(rospy.Duration(30.0))
tf_listener = tf2_ros.TransformListener(tf_buff)
#rospy.sleep(5.0)

print("TF transformācija")
while not rospy.is_shutdown():
    try:
        ee_to_kn = tf_buff.lookup_transform("la_flange", "lh_mfknuckle", rospy.Time(0))
        print("gatavs")
        break
    except (tf2_ros.LookupException, tf2_ros.ConnectivityException, tf2_ros.ExtrapolationException):
        rospy.sleep(0.5)

augsa = PoseStamped()
augsa.header.frame_id = 'world'
augsa.pose.position.x = resp.pose.position.x - ee_to_kn.transform.translation.x
augsa.pose.position.y = resp.pose.position.y +0.15 - ee_to_kn.transform.translation.y
augsa.pose.position.z = resp.pose.position.z - ee_to_kn.transform.translation.z + 0.5

target_high=PoseStamped()
target_high.header.frame_id = 'world'
#noņem offset no mērķa, lai roka ir virs bundžas
target_high.pose.position.x = resp.pose.position.x - ee_to_kn.transform.translation.x
target_high.pose.position.y = resp.pose.position.y + 0.15 - ee_to_kn.transform.translation.y
target_high.pose.position.z = resp.pose.position.z + 0.15 - ee_to_kn.transform.translation.z

target=PoseStamped()
target.header.frame_id = 'world'
#noņem offset no mērķa, lai roka ir pie bundžas
target.pose.position.x = resp.pose.position.x - ee_to_kn.transform.translation.x
target.pose.position.y = resp.pose.position.y + 0.08 - ee_to_kn.transform.translation.y
target.pose.position.z = resp.pose.position.z + 0.15 - ee_to_kn.transform.translation.z

prom=PoseStamped()
prom.header.frame_id = 'world'
prom.pose.position.x = target.pose.position.x + 0.08
prom.pose.position.y = target.pose.position.y - 0.2
prom.pose.position.z = target.pose.position.z

#target.pose.orientation.x = -0.441
#target.pose.orientation.y = 0.404
#target.pose.orientation.z = -0.593

q = quaternion_from_euler(math.pi/2, 0, 0)

augsa.pose.orientation.x = q[0]
augsa.pose.orientation.y = q[1]
augsa.pose.orientation.z = q[2]
augsa.pose.orientation.w = q[3]

target_high.pose.orientation.x=q[0]
target_high.pose.orientation.y=q[1]
target_high.pose.orientation.z=q[2]
target_high.pose.orientation.w=q[3]

target.pose.orientation.x=q[0]
target.pose.orientation.y=q[1]
target.pose.orientation.z=q[2]
target.pose.orientation.w=q[3]

prom.pose.orientation.x=q[0]
prom.pose.orientation.y=q[1]
prom.pose.orientation.z=q[2]
prom.pose.orientation.w=q[3]

can = PoseStamped()
can.header.frame_id="world"
can.pose.position.x = resp.pose.position.x
can.pose.position.y = resp.pose.position.y
can.pose.position.z = resp.pose.position.z + 0.15

#rospy.sleep(2.0)
#arm_commander._move_group_commander.set_start_state_to_current_state()
#arm_commander._move_group_commander.set_num_planning_attempts(10)
#arm_commander._move_group_commander.set_planning_time(15.0)

#print(f"Target: x={target.pose.position.x:.3f}, y={target.pose.position.y:.3f}, z={target.pose.position.z:.3f}")

print("atver plaukstu")
#hand_commander.move_to_named_target("open")
tveram("atvert")


print("augstais mērķis")
arm_commander.move_to_pose_target(augsa, wait=True)
arm_commander._move_group_commander.set_start_state_to_current_state()

print("patālais mērķis")
arm_commander.move_to_pose_target(target_high, wait=True)
arm_commander._move_group_commander.set_start_state_to_current_state()

scene.add_cylinder("pringles_can", can, height=0.23, radius=0.04)
rospy.sleep(2.0)

print("mēģina sasniegt mērķi")
result = arm_commander.move_to_pose_target(target, wait=True)
arm_commander._move_group_commander.set_start_state_to_current_state()

print("mēģina saķert")
tveram("saker")

print("ciešāk")
tveram("ciesak")

print("mēģina pielipināt")
hand_commander._move_group_commander.attach_object("pringles_can", "lh_mfdistal",
    ["lh_palm",          # links allowed to touch the object
     "lh_mfknuckle",
     "lh_ffknuckle",
     "lh_rfknuckle",
     "lh_lfknuckle",
     "lh_thknuckle",
     "lh_mfproximal",
     "lh_ffproximal",
     "lh_rfproximal",
     "lh_lfproximal",
     "lh_thproximal",
     "lh_mfmiddle",
     "lh_ffmiddle",
     "lh_rfmiddle",
     "lh_lfmiddle",
     "lh_thmiddle",
     "lh_mfdistal",
     "lh_ffdistal",
     "lh_rfdistal",
     "lh_lfdistal",
     "lh_thdistal"])

pielip()

scene.remove_world_object("pringles_can")

print("nesam?")
#arm_commander.move_to_pose_target(prom)
arm_commander.move_to_pose_target(augsa, wait=True)

print("atgriežam")
arm_commander.move_to_pose_target(target, wait=True)

print("mēģina atlipināt")
hand_commander._move_group_commander.detach_object("pringles_can")
atlip()

tveram("atvert")
#scene.add_cylinder("pringles_can", can, height=0.3, radius=0.06)
