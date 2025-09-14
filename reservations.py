import tkinter as tk
from tkinter import ttk, messagebox
import database

class ReservationsPage(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller

        title = tk.Label(self, text="Reservations", font=("Helvetica", 16, "bold"))
        title.pack(pady=10)

        cols = ("id", "name", "flight", "departure", "destination", "date", "seat")
        self.tree = ttk.Treeview(self, columns=cols, show="headings", height=12)
        headings = ["ID", "Name", "Flight No.", "Departure", "Destination", "Date", "Seat"]
        widths = [50, 180, 100, 100, 120, 100, 80]
        for col, hd, w in zip(cols, headings, widths):
            self.tree.heading(col, text=hd)
            self.tree.column(col, width=w, anchor="center")
        self.tree.pack(padx=10, pady=10, fill="x")

        btn_frame = tk.Frame(self)
        btn_frame.pack(pady=8)

        refresh_btn = ttk.Button(btn_frame, text="Refresh", command=self.refresh)
        refresh_btn.grid(row=0, column=0, padx=6)

        edit_btn = ttk.Button(btn_frame, text="Edit Selected", command=self.edit_selected)
        edit_btn.grid(row=0, column=1, padx=6)

        delete_btn = ttk.Button(btn_frame, text="Delete Selected", command=self.delete_selected)
        delete_btn.grid(row=0, column=2, padx=6)

        back_btn = ttk.Button(btn_frame, text="Back", command=lambda: controller.show_frame("HomePage"))
        back_btn.grid(row=0, column=3, padx=6)

        self.refresh()

    def refresh(self):
        # clear
        for item in self.tree.get_children():
            self.tree.delete(item)
        rows = database.get_all_reservations()
        for r in rows:
            # r: (id, name, flight_number, departure, destination, date, seat_number)
            self.tree.insert("", "end", iid=r[0], values=(r[0], r[1], r[2], r[3], r[4], r[5], r[6]))

    def edit_selected(self):
        sel = self.tree.selection()
        if not sel:
            messagebox.showwarning("Select", "Please select a reservation to edit.")
            return
        res_id = int(sel[0])
        self.controller.selected_reservation_id = res_id
        self.controller.show_frame("EditReservationPage")

    def delete_selected(self):
        sel = self.tree.selection()
        if not sel:
            messagebox.showwarning("Select", "Please select a reservation to delete.")
            return
        res_id = int(sel[0])
        confirm = messagebox.askyesno("Confirm", f"Delete reservation ID {res_id}?")
        if confirm:
            database.delete_reservation(res_id)
            messagebox.showinfo("Deleted", "Reservation deleted.")
            self.refresh()
