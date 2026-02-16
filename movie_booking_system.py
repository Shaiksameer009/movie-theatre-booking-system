# Movie Theatre Booking System

capacity = 350
remaining_seats = 350

total_bookings = 0
tickets_sold = 0
rejected_bookings = 0

while remaining_seats > 0:
    tickets = int(input("\nEnter number of tickets (0 to exit): "))

    # Exit condition
    if tickets == 0:
        break
    if tickets < 1 or tickets > 15:
        print("BOOKING REJECTED - Invalid number of tickets (1-15 only)")
        rejected_bookings += 1
        continue
    if tickets > remaining_seats:
        print("BOOKING REJECTED - Not enough seats available")
        rejected_bookings += 1
        continue

    valid_booking = True

    for i in range(tickets):
        age = int(input(f"Enter age for person {i+1}: "))

        if age < 12:
            valid_booking = False
            break   
    if not valid_booking:
        print("BOOKING REJECTED - Age restriction")
        rejected_bookings += 1
        continue   # Skip to next booking attempt
    print(f"BOOKING CONFIRMED - {tickets} tickets")
    total_bookings += 1
    tickets_sold += tickets
    remaining_seats -= tickets
    if remaining_seats == 0:
        print("\nTheatre is now FULL.")
        break
print("\n--- FINAL REPORT ---")
print("Total Bookings:", total_bookings)
print("Total Tickets Sold:", tickets_sold)
print("Rejected Bookings:", rejected_bookings)
print("Remaining Seats:", remaining_seats)
