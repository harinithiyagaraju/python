percent=int(input("enter water percent:"))
if percent==0:
    print("empty tank")
elif percent>=1 and percent<=25:
    print("Low water")
elif percent>=26 and percent<=75:
    print("Medium water")
elif percent>=76 and percent<=99:
    print("High water")
else:
    print("tank full")
