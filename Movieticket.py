
def booked(mov):
    a=input("enter whether you wish to book(Y/N):")
    if a=="Y" or a=="y":
        return "booking in process"
    elif a=="N" or a=="n":
        return "too bad book next time"


# noinspection unreachable-code
def movie(mov):
    if mov=="Ramayana":
         return "Ramayana"
    elif mov=="Avengers Doomsday":
         return "Avengers Doomsday"
    elif mov=="Godzilla Minus Zero":
         return "Godzilla Minus Zero"
    elif mov=="the Batman II":
         return "the Batman II"


# noinspection unreachable-code
def no(mov):
    n=int(input("enter no. of seats you wish to book:"))

    if mov=="Ramayana":
        return"kindly pay ",470*n
    elif mov=="Avengers Doomsday":
        return"kindly pay ", 580*n
    elif mov=="Godzilla Minus Zero":
        return"kindly pay ",540*n
    elif mov=="the Batman II":
        return"kindly pay ", 780*n
def theatre(mov):
    v=input("enter whether you wanna watch movie in 2D,3D,4D :")
    if v=="2D":
        return "2D available in screen1"
    elif v=="3D":
        return "3D  available in screen2"
    elif v=="4D":
        return "4D  available in screen3"
def timings(mov):
    print("The timings  for the  4  daily shows are:8,12,16,20")
    time=int(input("kindly enter  preferred time of choice from:8,12,16,20:"))

    if time==8:
         return "8AM"
    elif time==12:
         return "12PM"
    elif time==16:
         return "4PM"
    elif time==20:
         return "6PM"
print('''Movies currently available in theatres are
     1.Ramayana:470 per ticket
     2.Avengers Doomsday:580 per ticket
     3.Godzilla Minus Zero:540 per ticket
     4.the Batman II: 780 per ticket''')
mov=input("enter your movie name:")
b=booked(mov)
m=movie(mov)
pr=no(mov)
t=theatre(mov)
ty=timings(mov)
print(b," ",m," ",pr," ",t," ",ty," ","thank You for choosing PVR")



