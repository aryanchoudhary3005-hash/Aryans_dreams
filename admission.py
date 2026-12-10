import csv


def visit(name):
    return "Student Visited"

def admission(name):
    print("Department Details")
    print("1. Computer Science :35000")
    print("2. Bachelors of Commerce : 22500")
    print("3. Bachelors of Computer Applications : 32000")

    choice=input("Enter your choice ")

    if choice=="1":
        return "Computer Science"
    elif choice=="2":
        return "Bachelor of Commerce"
    elif choice=="3":
        return "Bachelor of Computer Applications"
    else:
        return "No"

def entry(name,department):
    file = open("data.csv","a",newline="")
    writer = csv.writer(file)
    writer.writerow([name,department])
    file.close()


name = input("Enter Your Name : ")
print(name," ",visit(name))
department = admission(name)

print("Data entry Status : ",entry(name,department))