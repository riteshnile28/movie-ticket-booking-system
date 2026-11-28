# 🎬 Movie Ticket Booking System (RN Prime Cinemas)

A simple, menu-driven **command-line Movie Ticket Booking System** written in Python. It lets a user view available seats, book a seat, cancel a booking, search a seat, and see seat counts, all from the terminal.

This project is a good beginner exercise in **Python lists, functions, loops, conditionals, and user input handling**.

---

## ✨ Features

- 📋 **View available seats**: see all seats that are still free
- 🎟️ **Book a seat**: reserve a seat by entering its number (e.g., `A1`)
- ❌ **Cancel a booking**: release a previously booked seat
- 👀 **View booked seats**: list all currently booked seats
- 🔍 **Search a seat**: check whether a seat is booked, available, or invalid
- 🔢 **Count seats**: show total available and total booked seats
- 🔠 Case-insensitive input (`a1` and `A1` both work)

---

## 🪑 Seat Layout

The theatre has 10 seats in 2 rows:

| Row | Seats |
|-----|-------|
| A   | A1, A2, A3, A4, A5 |
| B   | B1, B2, B3, B4, B5 |

---

## 🛠️ Tech Stack

- **Language:** Python 3.8+
- **Libraries:** None (uses only Python's built-in features)

---

## 🚀 Getting Started

### Prerequisites

Python 3.8 or higher installed. Check with:

```bash
python --version
```

### Installation

1. **Clone the repository**

```bash
git clone https://github.com/riteshnile28/movie-ticket-booking-system.git
cd movie-ticket-booking-system
```

2. **Run the program**

```bash
python movie_ticket_booking.py
```

> Prefer Jupyter Notebook? Open `python_project.ipynb` and run the cell.

---

## 📖 How to Use

When the program starts, you will see this menu:

```
Welcome to the RN prime cinemas

1: for Available Seats
2: for Seat Booking
3: for Cancel Booking
4: for view Booked Seats
5: for Search Booking
6: for Count Available Seats
7: for Exit
Which operation do you want to perform
```

| Option | What it does |
|--------|--------------|
| `1` | Shows all available seats |
| `2` | Asks for a seat number and books it |
| `3` | Asks for a seat number and cancels its booking |
| `4` | Shows all booked seats |
| `5` | Checks the status of a given seat |
| `6` | Shows the count of available and booked seats |
| `7` (or any other number) | Exits the program |

### Example Run

```
Which operation do you want to perform 2
Enter seat number to book a1
Seat Booked
['A1']
 Avaliable seats ['A2', 'A3', 'A4', 'A5', 'B1', 'B2', 'B3', 'B4', 'B5']

Which operation do you want to perform 6
Total Available Seats : 9
Total Booked Seats : 1
```

---

## 🧠 How It Works

The program uses two lists to track seat status:

- `available_seats`: seats that can still be booked
- `booked_seats`: seats that have been booked

| Function | Purpose |
|----------|---------|
| `showavailableseat()` | Prints all available seats |
| `bookSeat(book_seat_number)` | Moves a seat from available to booked |
| `cancelbooking(cancel_seat)` | Removes a seat from the booked list |
| `viewbookedseats()` | Prints the booked seats |
| `searchbooking(search_booking)` | Reports whether a seat is booked, available, or invalid |
| `countAvailableSeats()` | Prints total available and booked seat counts |
| `main()` | Runs the menu loop |

---

## 📁 Project Structure

```
movie-ticket-booking-system/
│
├── movie_ticket_booking.py     # Main program
├── python_project.ipynb        # Jupyter Notebook version
├── README.md                   # Project documentation
├── LICENSE                     # MIT License
└── .gitignore                  # Files Git should ignore
```

---

## 🔮 Future Improvements

- Return a cancelled seat back to the available seats list
- Add input validation so the program doesn't crash on non-numeric menu input
- Add customer name and phone number for each booking
- Support multiple movies and show timings
- Save bookings to a file or database so data persists after exit
- Add ticket price calculation and a billing summary
- Build a GUI using Tkinter or a web version using Flask

---

## 🤝 Contributing

Contributions, issues, and feature requests are welcome!

1. Fork the project
2. Create your feature branch: `git checkout -b feature/new-feature`
3. Commit your changes: `git commit -m "Add new feature"`
4. Push to the branch: `git push origin feature/new-feature`
5. Open a Pull Request

---

## 👤 Author

**Ritesh Nile**

- GitHub: [@riteshnile28](https://github.com/riteshnile28)
- Email: [riteshnile28@gmail.com](mailto:riteshnile28@gmail.com)
- Linkedin: https://www.linkedin.com/in/ritesh-nile28/
---

## 📄 License

This project is open source and available under the [MIT License](LICENSE).
