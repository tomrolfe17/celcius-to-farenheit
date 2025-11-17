import tkinter as tk
from tkinter import ttk

from about_window import AboutWindow




class Window(tk.Tk):
    """
    Main class for the Celcius to Farenheit converter application.
    
    Represents the main toplevel window.
    
    """

    def __init__(self):
        super().__init__()
        self.title("Celcius to Farenheit Converter")
        self.geometry("+50+50")
        self.resizable(False, False)
        self.rowconfigure(0, weight=1)
        self.columnconfigure(0, weight=1)

        self._configure_widgets()


    def _configure_widgets(self) -> None:
        """
        Internal function.
        
        Configure the widgets for the main application window.
        
        """
        menu = tk.Menu(self)

        app_menu = tk.Menu(menu, name='apple')
        app_menu.add_command(label="About CelctoFarh", 
            command=lambda: AboutWindow(self))
        menu.add_cascade(menu=app_menu)
        self.configure(menu=menu)


        # A container frame to hold all widgets in the toplevel window.
        # This is for stylistic purposes and toplevels are not part of
        # the themed widget set.
        container = ttk.Frame(self)
        container.grid(row=0, column=0, sticky="nsew")
        container.rowconfigure((0,1,2), weight=1)
        container.columnconfigure((0,1,2,3), weight=1)

        lbl_heading = ttk.Label(container, 
            text="Enter a temperature to Celcius to covert to Farenheit")
        lbl_heading.grid(row=0, column=0, columnspan=3, sticky="ew", padx=5, 
            pady=5)

        lbl_input = ttk.Label(container, text="Celcius (C):")
        lbl_input.grid(row=1, column=0, padx=5, pady=5)

        self.ent_input = ttk.Entry(container, justify="right", validate="key",
            validatecommand=(self.register(self._validate_float), "%P"))
        self.ent_input.grid(row=1, column=1, columnspan=2, sticky="ew", padx=5, 
            pady=5)
    
        lbl_output = ttk.Label(container, text="Farenheit: ")
        lbl_output.grid(row=2, column=0, sticky="ew", padx=(5,0), pady=5)

        self.output_var = tk.DoubleVar(value=0)
        lbl_output_var = ttk.Label(container, textvariable=self.output_var)
        lbl_output_var.grid(row=2, column=1, sticky="w", padx=(0,5), pady=5)
        
        btn_convert = ttk.Button(container, text="Convert", command=self._convert)
        btn_convert.grid(row=2, column=2, padx=5, pady=5)

        btn_clear = ttk.Button(container, text="Clear", command=self._clear)
        btn_clear.grid(row=2, column=3, padx=5, pady=5)


    def _validate_float(self, P) -> bool:
        """
        Internal function.
        
        Validates the entry input is a floating point number.
        
        """
        try:
            if float(P):
                return True
        except (ValueError, FloatingPointError):
            if P == '':
                return True
            elif P == '\b':
                return True
            elif P == 'DEL':
                return True
            else:
                return False
            

    def _clear(self) -> None:
        """
        Internal function.
        
        Clears the input widget and resets the output variable.
        
        """
        self.ent_input.delete(0, tk.END)
        self.output_var.set(0)


    def _convert(self) -> None:
        """
        Internal function.
        
        Calculates the temperature in farenheit from degrees celcius.
        
        """
        farh = 9.0 / 5.0 * (float(self.ent_input.get()) - 32.0)
        self.output_var.set(farh)