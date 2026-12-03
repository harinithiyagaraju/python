m1= int(input())
m2= int(input())
m3= int(input())
m4= int(input())
m5= int(input())
total=(m1 +m2 +m3 +m4 +m5)/5
if total>=90:
    print("Grade A")
elif total>=80:
    print("Grade B")
elif total>=70:
    print("Grade C")
elif total>=60:
    print("Grade D")
elif total>=50:
    print("Grade E")
else:
    print("Fail")
