#!/usr/bin/env python
# coding: utf-8

# In[ ]:


# Movie Ticket Booking System
available_seats=["A1", "A2" , "A3", "A4", "A5", "B1", "B2", "B3", "B4", "B5"]
booked_seats=[]
def showavailableseat():
    print("Available_seats")
    for seat in available_seats:
        if seat in booked_seats:
            print("Seat is booked")
        else:
            print(seat,end=' ')

def bookSeat(book_seat_number):
    if book_seat_number in available_seats:
        if book_seat_number in booked_seats:
            print("Seat Already booked")
        else:
            booked_seats.append(book_seat_number)
            print("Seat Booked")
            print(booked_seats,end=' ')
        if(book_seat_number in booked_seats):
            available_seats.remove(book_seat_number)
            print("\n Avaliable seats",available_seats)
    else:
        print("Seat is not available")


def cancelbooking(cancel_seat):
    if cancel_seat in booked_seats:
        booked_seats.remove(cancel_seat)
        print("Your Seat Canceled successfully")
    else:
        print("This Seat is not booked")


def viewbookedseats():
    for seat in booked_seats:
        print("Booked Seats",booked_seats)


def searchbooking(search_booking):
    if search_booking in booked_seats:
        print("this seat is booked")
    else:
        print()
        if search_booking in available_seats:

            print("Seat is Available")
        else:
            print("Invalid seat number")


def countAvailableSeats():
    print("Total Available Seats :",len(available_seats))
    print("Total Booked Seats :",len(booked_seats))


def main():
    while(True):
        print()
        print("Welcome to the RN prime cinemas")
        print()
        print("1: for Available Seats")
        print("2: for Seat Booking")
        print("3: for Cancel Booking")
        print("4: for view Booked Seats")
        print("5: for Search Booking")
        print("6: for Count Available Seats")
        print("7: for Exit")
        choice=int(input("Which operation do you want to perform "))
        if(choice == 1):
            showavailableseat()

        elif(choice == 2):
            book_seat_number=input("Enter seat number to book ").upper()
            bookSeat(book_seat_number)

        elif(choice == 3):
            cancel_seat=input("Enter your Seat Number to cancel your booking ").upper()
            cancelbooking(cancel_seat)

        elif(choice == 4):
            viewbookedseats()

        elif(choice == 5):
             search_booking=input("Enter your seat number ").upper()
             searchbooking(search_booking)

        elif(choice == 6):
            countAvailableSeats()
            print( )

        else:
            print("Thank you")
            break
main()


# In[ ]:




