source=input("SOURCE:")
destination=input("DESTINATION:")
print("FLIGHT RESERVATION DATE(for departure):")


date=int(input("DATE:"))
month=int(input("MONTH:"))
year=int(input("YEAR:"))

print("1.Domestic Flight")
print("2.International Flight")
num=int(input("Enter the number accordingly:"))

n=int(input("no. of tickets:"))
for i in range(1,n+1):
    print("PASSENGER_",i,"DETAILS:")
    name=input("NAME:")
    age=input("AGE:")
    print("MALE-->M          FEMALE-->F")
    gender=input("GENDER:")
    
    if(num==1):
        print("The classes available:")
        print("1.Economy Class")
        print("2.Premium Class")
        print("3.Business Class")
        classs=int(input("Enter the number accordingly:"))
    else:
        print("The classes available:")
        print("1.Economy Class")
        print("2.Premium Class")
        print("3.Business Class")
        print("4.First Class")
        classs=int(input("Enter the number accordingly:"))
    print("The seat preference:")
    print("1.Window Seat(A,F)")
    print("2.Aisle Seat(C,D)")
    print("3.Middle Seat(B,E)")
    pre=int(input("Enter the number accordingly:"))







if(num==1):
    print("The Flights available are:")
    print("1.IndiGo")
    print("2.Air India")
    print("3.Air India Express")
    print("4.Akasa Air")
    print("5.SpiceJet")
    print("6.Alliance Air")
    print("7.Star Air")
    print("8.Fly91")
    fly=int(input("Enter the no. accordingly:"))
else:
    print("The Flights available are:")
    print("1.IndiGo")
    print("2.Air India")
    print("3.Air India Express")
    print("4.Akasa Air")
    print("5.SpiceJet")
    print("6.Middle Eastern Carriers")
    print("7.Southeast Asian Carriers")
    print("8.European&American Carriers")
    fly=int(input("Enter the no. accordingly:"))









# Total rows and columns
rows = 30
cols = 6   # A B C D E F

# Create seating arrangement (All seats initially unbooked -> "O")
seats = []

for i in range(rows):
    row = []
    for j in range(cols):
        row.append("O")
    seats.append(row)

# n = int(input("Enter number of tickets: "))

for k in range(n):
    print("\nCurrent Seating Map:")
    
    print("   A B C D E F")
    for i in range(rows):
        print(i+1, end="  ")
        for j in range(cols):
            print(seats[i][j], end=" ")
        print()
    
    # r = int(input("Enter row number (1-30): "))
    if(num==1):
        if(classs==3):
            r=int(input("enter the row from 1 to 5:"))
        elif(classs==2):
            r=int(input("enter the row from 6 to 10:"))
        elif(classs==1):
            r=int(input("enter the row from 11 to 30:"))
    elif(num==2):
        if(classs==3):
            r=int(input("enter the row from 1 to 5:"))
        elif(classs==2):
            r=int(input("enter the row from 6 to 10:"))
        elif(classs==1):
            r=int(input("enter the row from 11 to 25:"))
        elif(classs==4):
            r=int(input("enter the row from 26 to 30:"))

    


    










    # c = input("Enter column (A-F): ")
    if(pre==1):
        print("choose A or F:")
        c=input()
    elif(pre==2):
        print("choose C or D:")
        c=input()
    elif(pre==3):
        print("choose B or E:")
        c=input()

    




    col_index = ord(c.upper()) - 65   # Convert A-F to 0-5
    
    if seats[r-1][col_index] == "O":
        seats[r-1][col_index] = "X"
        print("Seat Booked Successfully ✅")
    else:
        print("Seat Already Booked ❌ Try another seat")
        k -= 1

# Final Seating Map
print("\nFinal Seating Map:")
print("A B C D E F")
for i in range(rows):
    print(i+1, end="  ")
    for j in range(cols):
        print(seats[i][j], end=" ")
    print()