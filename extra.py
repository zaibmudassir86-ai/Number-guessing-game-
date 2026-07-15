def user_input():
    userinput1 = int(input("enter number :"))
    if userinput1 %2==0:
        print("even")
    else:
        print("odd")
    input1 = input("enter yes for further  or no for end :")
    if input1 == "yes":
                      user_input()
    else:
        print("no further program ") 
print(user_input())  
        