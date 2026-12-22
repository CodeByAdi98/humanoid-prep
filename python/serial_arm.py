# ═══════════════════════════════════════════════════════════════════════════
# serial_arm.py — safety check for a robot arm's joint commands
#
# FILES USED
#   joint_limits.csv : the manufacturer's joint limits datasheet, in the same
#                      folder as this script
#                      (one line per joint: name, lowest angle, highest angle in degrees)
#   serial_arm.py    : this file. Builds the arm from joint_limits.csv and checks commands.
#
# WHAT HAPPENS, IN ORDER
#   1. STARTUP  : the arm reads joint_limits.csv and builds one Joint per line
#   2. COMMAND  : a dict of commanded angles arrives, e.g. {"elbow": 150, ...}
#                 (here we type two test commands by hand; on a real robot they come
#                  from a motion planner or an operator)
#   3. CHECK    : the arm asks each joint "is your commanded angle allowed?"
#   4. DECISION : all joints say yes → True (safe to send to the motors)
#                 any joint says no  → False (reject the whole command)
# ═══════════════════════════════════════════════════════════════════════════

import csv
from pathlib import Path
from dataclasses import dataclass

SCRIPT_FOLDER = Path(__file__).parent     # the folder this script (and joint_limits.csv) is in


# ───────────────────────────────────────────────────────────────────────────
# Joint: ONE joint of the robot. Knows its own limits, checks ONE angle.
# ───────────────────────────────────────────────────────────────────────────
@dataclass
class Joint:
    name: str                   # e.g. "elbow"
    min_angle_degree: float     # e.g. 0.0   (mechanical stop, low side)
    max_angle_degree: float     # e.g. 135.0 (mechanical stop, high side)

    def is_angle_allowed(self, commanded_angle_deg):
        # True if the commanded angle lies between this joint's two stops
        return self.min_angle_degree <= commanded_angle_deg <= self.max_angle_degree         


# ───────────────────────────────────────────────────────────────────────────
# SerialArm: the WHOLE robot arm. Holds all its joints, checks a WHOLE command.
# ───────────────────────────────────────────────────────────────────────────
class SerialArm:

    def __init__(self):
        # STARTUP: read joint_limits.csv and build one Joint per line
        self.joint_list = []                                          # the arm's joints, in order
        with open(SCRIPT_FOLDER / "joint_limits.csv", newline="") as datasheet:
            for csv_row in csv.DictReader(datasheet):
                try:
                    min_angle_deg = float(csv_row["min_deg"])        # text → number
                    max_angle_deg = float(csv_row["max_deg"])
                except ValueError:
                    print(f"{csv_row['joint']}: bad number in joint_limits.csv, skipped")
                    continue
                new_joint = Joint(csv_row["joint"], min_angle_deg, max_angle_deg)
                self.joint_list.append(new_joint)

    def is_command_safe(self, joint_command):
        # CHECK: joint_command = {"shoulder": 30, "elbow": 150, ...}
        for joint in self.joint_list:                                  # each joint in turn
            commanded_angle_deg = joint_command[joint.name]            # its angle in this command
            if not joint.is_angle_allowed(commanded_angle_deg):        # ask the joint
                print(f"REJECTED: {joint.name} commanded {commanded_angle_deg}°, "
                      f"allowed {joint.min_angle_degree}° to {joint.max_angle_degree}°")
                return False                                           # one "no" is enough
        return True                                                    # every joint said yes

    def __repr__(self):
        return f"SerialArm with {len(self.joint_list)} joints: {self.joint_list}"

        


# ───────────────────────────────────────────────────────────────────────────
# BENCH TEST: runs only when this file is started directly
# ───────────────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    robot_arm = SerialArm()                             # 1. startup: reads joint_limits.csv
    print(robot_arm)

    safe_command   = {"shoulder": 30, "elbow": 90,  "wrist": 0, "hip": 45, "knee": 60, "ankle": 0}
    unsafe_command = {"shoulder": 30, "elbow": 150, "wrist": 0, "hip": 45, "knee": 60, "ankle": 0}

    print(robot_arm.is_command_safe(safe_command))      # 2–4. expect True
    print(robot_arm.is_command_safe(unsafe_command))    # 2–4. expect False, with a REJECTED line
