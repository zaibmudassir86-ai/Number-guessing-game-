"""#Match statement in python 
Day = int(input("day number is :"))
match Day:
    case 1:
        print("Monday")
    case 2:
        print("Tuesday")
    case 3:
        print("Wednesday")
    case 4:
        print("Thursday")
    case 5:
        print("Friday")
    case 6:
        print("Saturday")
    case 7:
        print("Sunday")
    #dafaulter like else in conditions 
    case _:
        print("None")

#Pipe character 
DAY = int(input("DAY is :"))
match DAY:
    case 1 | 2 | 3 | 4 | 5:
        print("5 days of week")
    case 6 | 7:
        print("Weekend")
    case _:
        print("None")


#including match in if
day = 7
month = 5
 
match day:
    case 1 | 2 | 3 | 4 | 5 if month == 4:
        print("a weekday in April")
    case 6 | 7 if month == 5:
        print("a weekday in may")"""

#mini project student admission system
student_type = input("enter student type (regular , scholarship , self , sports):")
match student_type:
    case "regular":
        print("Admission verified")
        print("Fee : 50K PKR")
    case "scholarship" :
        print("Admission approved")
        print("Fee :0 PKR")
    case "self":
        print("Admission verified")
        print("Fee : 80k PKR")
    case "sports":
        print("Admission verified")
        print("Fee : 30k PKR")
    case _:
        print("Invalid student type")