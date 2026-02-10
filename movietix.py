import sqlite3
from datetime import datetime

# Connect Database
conn = sqlite3.connect("movietix.db")
cursor = conn.cursor()


# Create Tables
def create_tables():

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS movies(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        hall TEXT,
        show_time TEXT,
        total_seats INTEGER,
        available_seats INTEGER
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS customers(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        phone TEXT
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS bookings(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        customer_id INTEGER,
        movie_id INTEGER,
        seats INTEGER,
        booking_date TEXT
    )
    """)

    conn.commit()


# Add Movie
def add_movie():

    name = input("Movie Name: ")
    hall = input("Hall Name: ")
    time = input("Show Time (e.g. 7PM): ")
    seats = int(input("Total Seats: "))

    cursor.execute("""
    INSERT INTO movies(name,hall,show_time,total_seats,available_seats)
    VALUES(?,?,?,?,?)
    """, (name, hall, time, seats, seats))

    conn.commit()

    print("Movie Added Successfully ✅")


# View Movies
def view_movies():

    cursor.execute("SELECT * FROM movies")
    data = cursor.fetchall()

    if not data:
        print("No Movies Found ❌")
        return

    print("\nAvailable Movies:")

    for m in data:
        print(f"ID:{m[0]} | {m[1]} | Hall:{m[2]} | Time:{m[3]} | Seats:{m[5]}")


# Register Customer
def add_customer():

    name = input("Customer Name: ")
    phone = input("Phone: ")

    cursor.execute("""
    INSERT INTO customers(name,phone)
    VALUES(?,?)
    """, (name, phone))

    conn.commit()

    print("Customer Registered ✅")


# View Customers
def view_customers():

    cursor.execute("SELECT * FROM customers")
    data = cursor.fetchall()

    if not data:
        print("No Customers ❌")
        return

    print("\nRegistered Customers:")

    for c in data:
        print(f"ID:{c[0]} | {c[1]} | {c[2]}")


# Book Ticket
def book_ticket():

    cid = input("Customer ID: ")
    mid = input("Movie ID: ")
    seats = int(input("Number of Seats: "))

    cursor.execute("""
    SELECT available_seats FROM movies WHERE id=?
    """, (mid,))

    movie = cursor.fetchone()

    if not movie:
        print("Movie Not Found ❌")
        return

    if movie[0] < seats:
        print("Not Enough Seats ❌")
        return

    date = datetime.now().strftime("%Y-%m-%d")

    cursor.execute("""
    INSERT INTO bookings(customer_id,movie_id,seats,booking_date)
    VALUES(?,?,?,?)
    """, (cid, mid, seats, date))

    cursor.execute("""
    UPDATE movies
    SET available_seats = available_seats - ?
    WHERE id=?
    """, (seats, mid))

    conn.commit()

    print("Ticket Booked Successfully ✅")


# View Bookings
def view_bookings():

    cursor.execute("""
    SELECT b.id, c.name, m.name, b.seats, b.booking_date
    FROM bookings b
    JOIN customers c ON b.customer_id=c.id
    JOIN movies m ON b.movie_id=m.id
    """)

    data = cursor.fetchall()

    if not data:
        print("No Bookings ❌")
        return

    print("\nBooking History:")

    for b in data:
        print(f"ID:{b[0]} | Customer:{b[1]} | Movie:{b[2]} | Seats:{b[3]} | Date:{b[4]}")


# Cancel Booking
def cancel_booking():

    bid = input("Booking ID: ")

    cursor.execute("""
    SELECT movie_id, seats FROM bookings WHERE id=?
    """, (bid,))

    booking = cursor.fetchone()

    if not booking:
        print("Booking Not Found ❌")
        return

    cursor.execute("""
    UPDATE movies
    SET available_seats = available_seats + ?
    WHERE id=?
    """, (booking[1], booking[0]))

    cursor.execute("""
    DELETE FROM bookings WHERE id=?
    """, (bid,))

    conn.commit()

    print("Booking Cancelled ✅")


# Main Menu
def main():

    create_tables()

    while True:

        print("\n====== MOVIETIX – Movie Ticket System ======")
        print("1. Add Movie")
        print("2. View Movies")
        print("3. Register Customer")
        print("4. View Customers")
        print("5. Book Ticket")
        print("6. View Bookings")
        print("7. Cancel Booking")
        print("8. Exit")

        choice = input("Choose (1-8): ")

        if choice == "1":
            add_movie()

        elif choice == "2":
            view_movies()

        elif choice == "3":
            add_customer()

        elif choice == "4":
            view_customers()

        elif choice == "5":
            book_ticket()

        elif choice == "6":
            view_bookings()

        elif choice == "7":
            cancel_booking()

        elif choice == "8":
            print("Thank You for Using MOVIETIX ❤️")
            break

        else:
            print("Invalid Choice ❌")


# Start Program
if __name__ == "__main__":
    main()