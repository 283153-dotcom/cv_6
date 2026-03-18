circle_1 = {"x": 0, "y": 0, "r": 2}
circle_2 = {"x": 3, "y": 0, "r": 1}


from circles_stats import has_intersection
result=has_intersection(circle_1, circle_2)
pocet_průseciku=result["intersection"]
if result["intersects"]:
    print(f"Kružnice se protínají a mají {pocet_průseciku} průsečíků.")
else:
    print(f"Kružnice se neprotínají, mají {pocet_průseciku} průsečíků.")