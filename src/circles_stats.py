import math
def radius_sum(r1, r2): #vrátí součet poloměrů
    sum_=r1+r2
    return sum_


def euclid_distance(x1, y1, x2, y2): #vrátí Euklidovskou vzdálenost mezi dvěma body
    distance = ((x2-x1)**2 + (y2-y1)**2) **0.5
    return distance


def has_intersection(circle_1, circle_2):   #vrátí slovník s informací o průniku
    intersects={"intersects":True,"intersection":0}
    x1, y1 = circle_1["center"]
    r1 = circle_1["radius"]

    x2, y2 = circle_2["center"]
    r2 = circle_2["radius"]

    d=euclid_distance(x1,y1,x2,y2)
    rs=radius_sum(r1,r2)
    if d<rs:
        intersects["intersection"]=2
    elif d>rs:
        intersects["intersection"]=0
        intersects["intersects"]=False
    elif math.isclose(d,rs):
        intersects["intersection"]=1
    else:
        print(f"Chyba v zadání kružnic.")
    return intersects
