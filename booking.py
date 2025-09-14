import tkinter as tk
from tkinter import ttk, messagebox
import database

class BookingPage(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller

        title = tk.Label(self, text="Book a Flight", font=("Helvetica", 16, "bold"))
        title.pack(pady=10)

        form = tk.Frame(self)
        form.pack(pady=10, padx=20, fill="x")

        labels = ["Name", "Flight Number", "Departure", "Destination", "Date (YYYY-MM-DD)", "Seat Number"]
        self.entries = {}

        for i, lab in enumerate(labels):
            tk.Label(form, text=lab).grid(row=i, column=0, sticky="w", pady=6)
            entry = ttk.Entry(form, width=40)
            entry.grid(row=i, column=1, pady=6, padx=8)
            self.entries[lab] = entry

        btn_frame = tk.Frame(self)
        btn_frame.pack(pady=15)

        submit_btn = ttk.Button(btn_frame, text="Submit", command=self.submit)
        submit_btn.grid(row=0, column=0, padx=8)

        back_btn = ttk.Button(btn_frame, text="Back", command=lambda: controller.show_frame("HomePage"))
        back_btn.grid(row=0, column=1, padx=8)

    def submit(self):
        name = self.entries["Name"].get().strip()
        flight_number = self.entries["Flight Number"].get().strip()
        departure = self.entries["Departure"].get().strip()
        destination = self.entries["Destination"].get().strip()
        date = self.entries["Date (YYYY-MM-DD)"].get().strip()
        seat = self.entries["Seat Number"].get().strip()

        if not name:
            messagebox.showwarning("Validation", "Name is required.")
            return

        # add to DB
        new_id = database.add_reservation(name, flight_number, departure, destination, date, seat)
        messagebox.showinfo("Done", f"Reservation created (ID: {new_id})")
        # clear form
        for e in self.entries.values():
            e.delete(0, tk.END)
        # go to reservations list
        self.controller.show_frame("ReservationsPage")
