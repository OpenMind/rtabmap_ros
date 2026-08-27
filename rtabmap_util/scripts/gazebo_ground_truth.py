import rospy
import tf

from tf2_msgs.msg import TFMessage
from gazebo_msgs.msg import LinkStates
from geometry_msgs.msg import TransformStamped


def callBack(link_states):
    """Publish the target Gazebo link pose as a ground-truth transform."""
    for name, pose in zip(link_states.name, link_states.pose):
        if name == gazebo_frame_id:
            break
    else:
        rospy.logwarn(
            'Gazebo link state "%s" not found; cannot generate ground truth.',
            gazebo_frame_id,
        )
        return

    transform = TransformStamped()
    transform.header.frame_id = frame_id
    transform.header.stamp = rospy.Time.now()
    transform.child_frame_id = child_frame_id

    transform.transform.translation.x = pose.position.x
    transform.transform.translation.y = pose.position.y
    transform.transform.translation.z = pose.position.z

    transform.transform.rotation.x = pose.orientation.x
    transform.transform.rotation.y = pose.orientation.y
    transform.transform.rotation.z = pose.orientation.z
    transform.transform.rotation.w = pose.orientation.w

    tf_pub.publish(TFMessage([transform]))


if __name__ == "__main__":
    rospy.init_node("generate_gazebo_ground_truth", disable_signals=True)

    frame_id = rospy.get_param("~frame_id", "world")
    child_frame_id = rospy.get_param("~child_frame_id", "base_link_gt")
    gazebo_frame_id = rospy.get_param("~gazebo_frame_id", "base_link")

    tf_pub = rospy.Publisher("/tf", TFMessage, queue_size=10)
    rospy.Subscriber("/gazebo/link_states", LinkStates, callBack)

    rospy.spin()
