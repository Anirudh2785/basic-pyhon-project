sub1 = float(input("put the first subject marks : "))
sub2 = float(input("put the second subject marks : "))
sub3 = float(input("put the third subject marks : "))

addition = sub1 + sub2 + sub3
average = addition/3
print("AVERAGE : ",average)

if sub1 >= 40 and sub2 >= 40 and sub3 >= 40 :
    if sub1 > 0 or sub1 < 100 and sub2 > 0 or sub2 < 100 and sub3 > 0 or sub3 < 100 :
        print("PASS")
    else:
        print ("ERROR")    
else :
    print ("FAIL")

