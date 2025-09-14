import tkinter as tk
from tkinter import ttk
import database

# import the page classes (files in same folder)
from home import HomePage
from booking import BookingPage
from reservations import ReservationsPage
from edit_reservation import EditReservationPage

class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Simple Flight Reservation")
        self.geometry("900x560")
        self.resizable(False, False)

        # init database
        database.init_db()

        container = tk.Frame(self)
        container.pack(fill="both", expand=True)
        container.grid_rowconfigure(0, weight=1)
        container.grid_columnconfigure(0, weight=1)

        self.frames = {}
        self.selected_reservation_id = None  # used to pass id to edit page

        for F in (HomePage, BookingPage, ReservationsPage, EditReservationPage):
            page_name = F.__name__
            frame = F(parent=container, controller=self)
            self.frames[page_name] = frame
            frame.grid(row=0, column=0, sticky="nsew")

        self.show_frame("HomePage")

    def show_frame(self, page_name):
        frame = self.frames[page_name]
        # call refresh if exists (useful to reload data)
        if hasattr(frame, "refresh"):
            frame.refresh()
        frame.tkraise()

if __name__ == "__main__":
    app = App()
    app.mainloop()
