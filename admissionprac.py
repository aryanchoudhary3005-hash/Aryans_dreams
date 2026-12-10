import csv
def visited(name):
    return "has visited"
def department(name):
    print("choose a department")
    print("1.GIGA programme:fees 1250000")
    print("2.Bachelor of Engineering in Ai and Data Science:fees 127000")
    print("3.Bachelor of Digital green sciences:fees 456900")
    choice=input("enter your choice:")
    if choice=="1":
        return "in GIGA programme"
    elif choice=="2":
        return"in Bachelor of Engineering in Ai and Data Science"
    elif choice=="3":
        return "in Bachelor of Digital green sciences"
    else:
        print("either choice is wrong or candidate not registered")

def file(name,choice):
      f=open("admin.csv","a",newline='')
      w=csv.writer(f)
      w.writerow([name,choice])
      f.close()

name=input("enter your name:")
choice=department(name)
print(name," ",visited(name))
print("data entry: ",file(name,choice))

