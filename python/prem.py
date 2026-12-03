age=int(input())
if age<18:
    print("Not eligible")
elif age>=18 and age<=30:
    print("eligible-premium:Rs.5000")
elif age>=31 and age<=45:
    print("eligible-premium:Rs.7000")
elif age>=46 and age<=60:
    print("eligible-premium:Rs.10000")
else:
    print("not eligible")
        
