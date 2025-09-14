import tkinter as tk
from tkinter import ttk, messagebox
import database

class EditReservationPage(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller

        title = tk.Label(self, text="Edit Reservation", font=("Helvetica", 16, "bold"))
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
        btn_frame.pack(pady=12)

        update_btn = ttk.Button(btn_frame, text="Update", command=self.update_reservation)
        update_btn.grid(row=0, column=0, padx=8)

        delete_btn = ttk.Button(btn_frame, text="Delete", command=self.delete_reservation)
        delete_btn.grid(row=0, column=1, padx=8)

        back_btn = ttk.Button(btn_frame, text="Back", command=lambda: controller.show_frame("ReservationsPage"))
        back_btn.grid(row=0, column=2, padx=8)

    def refresh(self):
        # called when page is shown
        res_id = self.controller.selected_reservation_id
        if not res_id:
            # nothing selected; go back
            return
        row = database.get_reservation(res_id)
        if not row:
            messagebox.showerror("Error", "Reservation not found")
            self.controller.show_frame("ReservationsPage")
            return
        # row: (id, name, flight_number, departure, destination, date, seat_number)
        labels = list(self.entries.keys())
        values = [row[1], row[2] or "", row[3] or "", row[4] or "", row[5] or "", row[6] or ""]
        for lab, val in zip(labels, values):
            e = self.entries[lab]
            e.delete(0, tk.END)
            e.insert(0, val)

    def update_reservation(self):
        res_id = self.controller.selected_reservation_id
        if not res_id:
            return
        name = self.entries["Name"].get().strip()
        flight_number = self.entries["Flight Number"].get().strip()
        departure = self.entries["Departure"].get().strip()
        destination = self.entries["Destination"].get().strip()
        date = self.entries["Date (YYYY-MM-DD)"].get().strip()
        seat = self.entries["Seat Number"].get().strip()

        if not name:
            messagebox.showwarning("Validation", "Name is required.")
            return

        database.update_reservation(res_id, name, flight_number, departure, destination, date, seat)
        messagebox.showinfo("Updated", "Reservation updated successfully.")
        self.controller.show_frame("ReservationsPage")

    def delete_reservation(self):
        res_id = self.controller.selected_reservation_id
        if not res_id:
            return
        confirm = messagebox.askyesno("Confirm", f"Delete reservation ID {res_id}?")
        if confirm:
            database.delete_reservation(res_id)
            messagebox.showinfo("Deleted", "Reservation deleted.")
            self.controller.show_frame("ReservationsPage")
