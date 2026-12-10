def bookingstatus(name):
    s=input("enter if you wanna book (choice in(Y/N)) .: ")
    if s=="Y"or s=="y":
        return "has booked"
    else:
        return "not booked"
def type(name):
     print("Bus type details and cost per seat booked: ")
     print("1.non-AC; price per ticket:240 ")
     print("2.recliner;price per ticket:440 ")
     print("3.AC; price per ticket:1440 ")
     print("4.sleeper;price per ticket:2440 ")

     if x=="1":
         return "non-AC"
     elif x=="2":
         return "recliner"
     elif x=="3":
         return "AC"
     elif x=="4":
         return "sleeper"
     else:
         return "kindly re-enter your choice no."
def no(name):
    n=int(input("enter no. of seats you want to book: "))

    if x=="1":
        return "kindly pay:",240*n
    elif x=="2":
        return"kindly pay:",440 *n
    elif x=="3":
        return"kindly pay:",1440*n
    elif x=="4":
        return"kindly pay:",2440 *n
    else:
        return"no fee required you sure you wanna book your choice."
name=input("enter your name.: ")
x = input("enter your choice no.: ")
t=type(name)
price=no(name)
print(name,"",t,"",price)