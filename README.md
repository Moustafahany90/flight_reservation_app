<!-- +# Flight Reservation System

A simple desktop application for managing flight reservations built with Python and Tkinter.

## Features

- **Book Flights**: Add new flight reservations with passenger details
- **View Reservations**: Display all reservations in a table format
- **Edit Reservations**: Modify existing reservation details
- **Delete Reservations**: Remove reservations from the system
- **SQLite Database**: Persistent storage using SQLite

## Requirements

- Python 3.x
- Tkinter (usually included with Python)
- SQLite3 (usually included with Python)

## Installation

1. Clone or download the project files
2. Ensure Python 3.x is installed
3. Install any additional dependencies if needed (check requirements.txt)

## Usage

Run the application:

```bash
python main.py
```

The application will open a GUI window with the following pages:

- **Home**: Welcome screen with navigation buttons
- **Book Flight**: Form to enter reservation details
- **View Reservations**: Table showing all reservations with edit/delete options
- **Edit Reservation**: Form to modify selected reservation

## Database Schema

The application uses a SQLite database (`flights.db`) with a single table:

```sql
CREATE TABLE reservations (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    flight_number TEXT,
    departure TEXT,
    destination TEXT,
    date TEXT,
    seat TEXT
);
```

## File Structure

- `main.py`: Main application entry point and GUI setup
- `database.py`: Database operations and schema
- `home.py`: Home page implementation
- `booking.py`: Flight booking page
- `reservations.py`: Reservations list page
- `edit_reservation.py`: Edit reservation page
- `requirements.txt`: Python dependencies
- `flights.db`: SQLite database file

## Contributing

Feel free to submit issues and enhancement requests. -->