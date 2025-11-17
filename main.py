import tkinter as tk
from tkinter import ttk

from window import Window


def main() -> None:
    """Entry point for the Celcius to Farenheit Converter program."""

    app = Window()
    app.mainloop()

if __name__ == "__main__":
    main()