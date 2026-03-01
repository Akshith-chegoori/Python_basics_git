plane=[]
bookings = {}
booking_counter = 1
BUSINESS_PRICE = 10000
ECONOMY_PRICE = 5000
WINDOW_EXTRA = 2000

total_revenue = 0
for i in range(0,30):
        z=["O","O","O","O","O","O",]
        plane.append(z)
def book_seat(plane, class_choice, window_pref):
    global booking_counter
    global total_revenue

    if class_choice == 1:
        start = 0
        end = 5
    else:
        start = 5
        end = 30

    if window_pref == 1:
        preferred_cols = [0, 5]
    else:
        preferred_cols = [0, 1, 2, 3, 4, 5]

    for i in range(start, end):
        for j in preferred_cols:
            if plane[i][j] == "O":

                plane[i][j] = "X"

                seat_number = f"{i+1}{chr(j+65)}"
                booking_id = f"B2026{booking_counter}"
                name = input("Enter passenger name: ")

                if class_choice == 1:
                    price = BUSINESS_PRICE
                    class_type = "Business"
                else:
                    price = ECONOMY_PRICE
                    class_type = "Economy"

                if j in [0, 5]:
                    price += WINDOW_EXTRA
                    window_type = "Window"
                else:
                    window_type = "Normal"
                if meals==1:
                    menu="Veg" 
                else:
                    menu="Non Veg"    

                bookings[booking_id] = {
                    "name": name,
                    "seat": seat_number,
                    "class": class_type,
                    "type": window_type,
                    "price": price,
                    "meals":menu
                }

                total_revenue += price
                booking_counter += 1

                print("\nBooking successful!")
                print("\n----- Booking Summary -----")
                print(f"Name: {name}")
                print(f"Class: {class_type}")
                print(f"Seat: {seat_number}")
                print(f"Seat Type: {window_type}")
                print(f"Total Amount: ₹{price}")
                print(f"Booking ID: {booking_id}")
                print(f"Menu:{menu}")
                print("---------------------------")

                return

    print("Sorry! No seats available in this class.")
def display_seats(plane):
    print("\n   A B C   D E F")
    print("----------------------")

    for i in range(30):
        print(f"{i+1:2}", end=" ")
        
        for j in range(6):
            if j == 3:
                print("   ", end=" ")
            print(plane[i][j], end=" ")
        
        print()
def cancel_seat(plane):
    booking_id = input("Enter your Booking ID to cancel: ")

    if booking_id in bookings:

        seat = bookings[booking_id]["seat"]

        row = int(seat[:-1]) - 1
        col = ord(seat[-1]) - 65

        plane[row][col] = "O"

        print(f"Booking {booking_id} cancelled successfully!")

        del bookings[booking_id]

    else:
        print("Invalid Booking ID.")
while True:
    print("\n1. Book Seat")
    print("2. Cancel Seat")
    print("3. Display Seats")
    print("4. Exit")
    try:
        choice = int(input("Enter choice: "))
    except ValueError:
        print("Please enter a valid number.")
        continue

    if choice == 1 :
        try:
           ti = int(input("Enter 1 for Business, 2 for Economy: "))
           if ti not in [1, 2]:
                print("Invalid class choice.")
                continue
        except ValueError:
            print("Please enter 1 or 2.")
            continue
        try:
            win = int(input("Enter 1 for Window, 2 for No Preference: "))
            if win not in [1, 2]:
                print("Invalid seat preference.")
                continue
        except ValueError:
            print("Please enter 1 or 2.")
            continue
        try:
            meals=int(input("Enter 1 for veg 2 for, 2 for non veg"))
            if meals not in [1,2]:
                print("Invalid meal choice")
                continue
        except ValueError:
            print("Please enter 1 or 2")
            continue    
        book_seat(plane, ti, win)

    elif choice == 2:
        cancel_seat(plane)

    elif choice == 3:
        display_seats(plane)

    elif choice == 4:
        print("Exiting system...")
        break