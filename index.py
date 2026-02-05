import tkinter as tk

def convert_length():
    try:
        inches = float(entry.get())
        centimeters = inches * 2.54
        result_label.config(text=f"{inches} inches = {centimeters:.2f} cm")
    except ValueError:
        result_label.config(text="Please enter a valid number.")

# Create main window
root = tk.Tk()
root.title("Inches to Centimeters Converter")

# Input field
tk.Label(root, text="Enter length in inches:").pack(pady=5)
entry = tk.Entry(root)
entry.pack(pady=5)

# Convert button
convert_button = tk.Button(root, text="Convert", command=convert_length)
convert_button.pack(pady=5)

# Result label
result_label = tk.Label(root, text="")
result_label.pack(pady=10)

# Run the application
root.mainloop()