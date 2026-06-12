#!/usr/bin/env python3

#rokai jāsasniedz pringles bundža. roka aizsniedzas par tālu, jāhardcodo plaukstas - end effector attāluma starpība
import rospy
from sr_robot_commander.sr_arm_commander import SrArmCommander
from sr_robot_commander.sr_hand_commander import SrHandCommander
from gazebo_msgs.srv import GetModelState
from geometry_msgs.msg import PoseStamped
from tf.transformations import quaternion_from_euler
import math
from moveit_commander import PlanningSceneInterface

print("init")
rospy.init_node("sasniegt", anonymous=True)
rospy.sleep(2.0)

print("arm")
arm_commander = SrArmCommander(name="left_arm", set_ground=True)
rospy.sleep(1.0)
print("hand")
hand_commander = SrHandCommander(name="left_hand", prefix="lh")
rospy.sleep(2.0)

print("commanders done")

scene = PlanningSceneInterface()
rospy.sleep(1.0)

rospy.wait_for_service('/gazebo/get_model_state')
get_state = rospy.ServiceProxy('/gazebo/get_model_state', GetModelState)
resp = get_state(model_name='pringles_can', relative_entity_name='world')
target_pose = resp.pose

can = PoseStamped()
can.header.frame_id="world"
can.pose=resp.pose

rospy.sleep(1.0)


target = PoseStamped()
target.header.frame_id='world'
target.pose.position.x = resp.pose.position.x+0.25
target.pose.position.y = resp.pose.position.y
target.pose.position.z = resp.pose.position.z+0.5

print(f"Can position: x={resp.pose.position.x}, y={resp.pose.position.y}, z={resp.pose.position.z}")
print(f"Target z: {resp.pose.position.z + 0.25}")

#target.pose.orientation.x=-0.34
#target.pose.orientation.y=0.366
#target.pose.orientation.z=-0.597
#target.pose.orientation.w=0.627

arm_commander.move_to_named_target("la_up")
rospy.sleep(2.0)
arm_commander._move_group_commander.set_start_state_to_current_state()
arm_commander._move_group_commander.set_num_planning_attempts(10)
arm_commander._move_group_commander.set_planning_time(15.0)

hand_commander.move_to_named_target("open")
#arm_commander.move_to_pose_target(target, wait=True)

arm_commander._move_group_commander.set_pose_target(target)
success, plan, time, error = arm_commander._move_group_commander.plan()
print(f"Planning success: {success}")
print(f"Error: {error}")
print(f"Plan points: {len(plan.joint_trajectory.points)}")

if success:
    arm_commander._move_group_commander.execute(plan, wait=True)
else:
    print("L")

scene.add_cylinder("pringles_can", can, height=0.3, radius=0.06)

