import tkinter as tk

def setup_main_window():
    """Configures the root window properties."""
    root = tk.Tk()
    root.title("Python Weather Pro")
    root.geometry("350x450")
    root.configure(bg="#f0f3f5") # Light gray-blue background
    return root

def create_input_section(parent):
    """Creates the search bar and label."""
    tk.Label(
        parent, 
        text="Enter City Name", 
        font=("Helvetica", 12, "bold"),
        bg="#f0f3f5",
        fg="#34495e"
    ).pack(pady=(20, 5))
    
    entry = tk.Entry(
        parent, 
        font=("Helvetica", 14), 
        justify="center",
        bd=0,
        highlightthickness=2,
        highlightbackground="#d1d8e0",
        highlightcolor="#3498db"
    )
    entry.pack(pady=10, padx=40, fill="x")
    return entry

def create_display_area(parent):
    """Creates the area where weather results are shown."""
    display_frame = tk.Frame(parent, bg="white", bd=1, relief="flat")
    display_frame.pack(pady=20, padx=30, fill="both", expand=True)
    
    result_label = tk.Label(
        display_frame, 
        text="Search for a city...", 
        font=("Helvetica", 11),
        bg="white",
        fg="#7f8c8d",
        wraplength=200,
        justify="center"
    )
    result_label.pack(expand=True)
    return result_label

def create_buttons(parent, search_callback, clear_callback):
    """Creates the action buttons."""
    btn_frame = tk.Frame(parent, bg="#f0f3f5")
    btn_frame.pack(side="bottom", fill="x", pady=20)

    search_btn = tk.Button(
        btn_frame, 
        text="Search", 
        command=search_callback,
        bg="#3498db", 
        fg="white",
        font=("Helvetica", 10, "bold"),
        relief="flat",
        padx=20,
        pady=5,
        cursor="hand2"
    )
    search_btn.pack(side="left", expand=True)

    clear_btn = tk.Button(
        btn_frame, 
        text="Clear", 
        command=clear_callback,
        bg="#95a5a6",
        fg="white",
        font=("Helvetica", 10),
        relief="flat",
        padx=20,
        pady=5,
        cursor="hand2"
    )
    clear_btn.pack(side="right", expand=True)