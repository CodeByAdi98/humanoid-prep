import math
joint_data = {"shoulder":(-90,90), "elbow":(0,135), "wrist":(-60, 60), "hip":(-30,120), "knee":(0,130), "ankle":(-45,30)}

print(f"{'joint':<12} {'min°':>8} {'max°':>6} {'min rad':>9} {'max rad':>9} {'range°':>7}")
print("-------------------------------------------------------")
for name, (min, max) in joint_data.items():
    print(f"{name:<12} {min:>8.1f} {max:>6.1f} {math.radians(min):>9.3f} {math.radians(max):>9.3f} {(max-min):>7.1f} {'narrow' if (max-min)<130 else ''}")

narrow = {name for name, (min, max) in joint_data.items() if (max - min) < 130}
print(f"Narrow joints (range < 130°):", ', '.join(sorted(narrow)))