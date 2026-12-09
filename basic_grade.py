marks = float(input("enter your marks : "))

if marks < 0 or marks > 100 :
    print ("Error")
elif marks <= 39:
    print ("FAIL")
elif marks <= 50:
    print ("E")
elif marks <= 60:
    print ("D")
elif marks <= 70:
    print ("C")
elif marks <= 80:
    print ("B")
elif marks <= 90:
    print ("A")
else :
    print("A+")