sub1 = float(input("enter 1st subject marks : "))
sub2 = float(input("enter 2nd subject marks : "))
sub3 = float(input("enter 3rd subject marks : "))
sub4 = float(input("enter 4th subject marks : "))
sub5 = float(input("enter 5th subject marks : "))

add = sub1 + sub2 + sub3 + sub4 + sub5 
percentage = (add / 500)*100 

if percentage > 0 or percentage < 100 :
    print("PERCENTAGE : ",percentage,"%" )
    if sub1 < 0 or sub1 > 100 :
        print ("Error")
    elif sub1 <= 39:
        print ("enter 1st subject marke : ",sub1)
        print ("enter 1st subject grade : FAIL")
    elif sub1 <= 50:
        print ("enter 1st subject marke : ",sub1)
        print ("enter 1st subject grade : E")
    elif sub1 <= 60:
        print ("enter 1st subject marke : ",sub1)
        print ("enter 1st subject grade : D")
    elif sub1 <= 70:
        print ("enter 1st subject marke : ",sub1)
        print ("enter 1st subject grade : C")
    elif sub1 <= 80:
        print ("enter 1st subject marke : ",sub1)
        print ("enter 1st subject grade : B")
    elif sub1 <= 90:
        print ("enter 1st subject marke : ",sub1)
        print ("enter 1st subject grade : A")
    else :
        print ("enter 1st subject marke : ",sub1)
        print("enter 1st subject grade : A+")

    if sub2 < 0 or sub2 > 100 :
        print ("Error")
    elif sub2 <= 39:
        print ("enter 2nd subject marke : ",sub2)
        print ("enter 2nd subject grade : FAIL")
    elif sub2 <= 50:
        print ("enter 2nd subject marke : ",sub2)
        print ("enter 2nd subject grade : E")
    elif sub2 <= 60:
        print ("enter 2nd subject marke : ",sub1)
        print ("enter 2nd subject grade : D")
    elif sub2 <= 70:
        print ("enter 2nd subject marke : ",sub1)
        print ("enter 2nd subject grade : C")
    elif sub2 <= 80:
        print ("enter 2nd subject marke : ",sub1)
        print ("enter 2nd subject grade : B")
    elif sub2 <= 90:
        print ("enter 2nd subject marke : ",sub1)
        print ("enter 2nd subject grade : A")
    else :
        print ("enter 2nd subject marke : ",sub1)
        print("enter 2nd subject grade : A+")

    if sub3 < 0 or sub3 > 100 :
        print ("Error")
    elif sub3 <= 39:
        print ("enter 3rd subject marke : ",sub3)
        print ("enter 3rd subject grade : FAIL")
    elif sub1 <= 50:
        print ("enter 3rd subject marke : ",sub3)
        print ("enter 3rd subject grade : E")
    elif sub1 <= 60:
        print ("enter 3rd subject marke : ",sub3)
        print ("enter 3rd subject grade : D")
    elif sub1 <= 70:
        print ("enter 3rd subject marke : ",sub3)
        print ("enter 3rd subject grade : C")
    elif sub1 <= 80:
        print ("enter 3rd subject marke : ",sub3)
        print ("enter 3rd subject grade : B")
    elif sub1 <= 90:
        print ("enter 3rd subject marke : ",sub3)
        print ("enter 3rd subject grade : A")
    else :
        print ("enter 3rd subject marke : ",sub3)
        print("enter 3rd subject grade : A+")

    if sub4 < 0 or sub4 > 100 :
        print ("Error")
    elif sub4 <= 39:
        print ("enter 4th subject marke : ",sub4)
        print ("enter 4th subject grade : FAIL")
    elif sub4 <= 50:
        print ("enter 4th subject marke : ",sub4)
        print ("enter 4th subject grade : E")
    elif sub4 <= 60:
        print ("enter 4th subject marke : ",sub4)
        print ("enter 4th subject grade : D")
    elif sub4 <= 70:
        print ("enter 4th subject marke : ",sub4)
        print ("enter 4th subject grade : C")
    elif sub4 <= 80:
        print ("enter 4th subject marke : ",sub4)
        print ("enter 4th subject grade : B")
    elif sub4 <= 90:
        print ("enter 4th subject marke : ",sub4)
        print ("enter 4th subject grade : A")
    else :
        print ("enter 4th subject marke : ",sub4)
        print("enter 4th subject grade : A+")

    if sub5 < 0 or sub5 > 100 :
        print ("Error")
    elif sub5 <= 39:
        print ("enter 5th subject marke : ",sub5)
        print ("enter 5th subject grade : FAIL")
    elif sub5 <= 50:
        print ("enter 5th subject marke : ",sub5)
        print ("enter 5th subject grade : E")
    elif sub5 <= 60:
        print ("enter 5th subject marke : ",sub5)
        print ("enter 5th subject grade : D")
    elif sub5 <= 70:
        print ("enter 5th subject marke : ",sub5)
        print ("enter 5th subject grade : C")
    elif sub5 <= 80:
        print ("enter 5th subject marke : ",sub5)
        print ("enter 5th subject grade : B")
    elif sub5 <= 90:
        print ("enter 5th subject marke : ",sub5)
        print ("enter 5th subject grade : A")
    else :
        print ("enter 5th subject marke : ",sub5)
        print("enter 5th subject grade : A+")
else :
    print("ERROR")