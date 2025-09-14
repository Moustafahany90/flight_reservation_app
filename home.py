import tkinter as tk
from tkinter import ttk

class HomePage(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller

        lbl = tk.Label(self, text="Flight Reservation System", font=("Helvetica", 20, "bold"))
        lbl.pack(pady=20)

        btn_frame = tk.Frame(self)
        btn_frame.pack(pady=30)

        book_btn = ttk.Button(btn_frame, text="Book Flight", width=20,
                              command=lambda: controller.show_frame("BookingPage"))
        book_btn.grid(row=0, column=0, padx=10, pady=10)

        view_btn = ttk.Button(btn_frame, text="View Reservations", width=20,
                              command=lambda: controller.show_frame("ReservationsPage"))
        view_btn.grid(row=0, column=1, padx=10, pady=10)
