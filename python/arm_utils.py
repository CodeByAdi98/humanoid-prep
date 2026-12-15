import math

def deg_to_rad(deg):
    rad = math.radians(deg)
    return rad

def rad_to_deg(rad):
    deg = math.degrees(rad)
    return deg

def clamp(angle, lo, hi):
    if lo > hi:
        raise ValueError("lower limit shouldn't be higher than upper limit")
        return (f"{lo} is lesser than {hi}") #this line never runs, since its after the raise
    
    elif angle < lo:
        return lo

    elif angle > hi:
        return hi

    else:
        return angle



def reach(l1, l2):
    if l1 <= 0 or l2 <= 0:
        raise ValueError("links cannot be negative")
        # note: nothing after a raise runs

    max_reach = l1 + l2
    min_reach = abs(l1 - l2)
    return (max_reach, min_reach)



if __name__ == "__main__":
    print(clamp(100, -90, 90))     # expect 90
    print(clamp(-10, 0, 135))      # expect 0
    print(clamp(30, -60, 60))      # expect 30
    #print(clamp(80, 120, 100))
    print(reach(0.3, 0.4))

    try:
        print(clamp(50, 90, 0))
    except ValueError as e:
        print("Rejected:", e)      # expect the lo > hi message

    try:
        print(reach(-0.1, 0.2))
    except ValueError as e:
        print("Rejected:", e)      # expect the negative-length message