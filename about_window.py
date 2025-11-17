import tkinter as tk
from tkinter import ttk




class AboutWindow(tk.Toplevel):
    """A toplevel window describing the application."""

    def __init__(self, parent):
        super().__init__(parent)
        self.title("About Celcius to Farenheit")

        container = ttk.Frame(self)
        container.grid(row=0, column=0, sticky="nsew")
        container.rowconfigure(0, weight=1)
        container.columnconfigure(0, weight=1)

        label = ttk.Label(container, text="Welcome to the Celcius to Farenheit program!")
        label.grid(row=0, column=0, padx=10, pady=10)