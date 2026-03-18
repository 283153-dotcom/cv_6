import math
def radius_sum(r1, r2): #vrátí součet poloměrů
    sum_=r1+r2
    return sum_


def euclid_distance(x1, y1, x2, y2): #vrátí Euklidovskou vzdálenost mezi dvěma body
    distance = ((x2-x1)**2 + (y2-y1)**2) **0.5
    return distance


def has_intersection(circle_1, circle_2):   #vrátí slovník s informací o průniku
    x1=circle_1["x"]
    y1 = circle_1["y"]
    x2 = circle_2["x"]
    y2 = circle_2["x"]
    r1 = circle_1["r"]
    r2 = circle_2["r"]
    slovnik={"intersects":True,"intersection":0}
    d=euclid_distance(x1,y1,x2,y2)
    rs=radius_sum(r1,r2)
    if d<rs:
        slovnik["intersection"]=2
    elif d>rs:
        slovnik["intersection"]=0
        slovnik["intersects"]=False
    elif math.isclose(d,rs):
        slovnik["intersection"]=1
    else:
        print(f"Chyba v zadání kružnic.")
    return slovnik

