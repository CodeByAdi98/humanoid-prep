import arm_utils

joint_data = {"shoulder":(-90,90), "elbow":(0, 135), "wrist":(-60, 60), "hip":(-30,120), "knee":(0,130), "ankle":(-45,30)}

commanded = {"shoulder": 100, "elbow": -10, "wrist": 30}

for name, angle in commanded.items():
    lo, hi = joint_data[name]
    try:
        clamped = arm_utils.clamp(angle, lo, hi)     # only this line can raise ValueError
    except ValueError as e:
        print(f"{name}: rejected - {e}")
        continue                                     # skip to the next joint
    rad = arm_utils.deg_to_rad(clamped)
    print(f"{name}: commanded {angle:.1f}°, clamped {clamped:.1f} ({rad:.3f} rad)")
        

max_r, min_r = arm_utils.reach(0.4, 0.3)
print(f"Reach: max {max_r:.2f} m, min {min_r:.2f} m")

try:
    arm_utils.clamp(50, 90, 0)
except ValueError as e:
    print("Rejected:", e)