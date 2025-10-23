import tkinter as tk

# Create the main application window
root = tk.Tk()
root.title("Simple GUI")          # Set window title
root.geometry("1080x720")         # Set window size
root.config(bg="gray")    # Set background color

# Add a label inside the window
label = tk.Label(root, text="Hello BSIT 3A!", font=("Arial", 17), width=20, height=10, bg="yellow")
label.pack(pady=20)               # Pack the label with vertical padding

label2 = tk.Label(root, text="this is label 2", bg="white", width=20, height=10)
label2.pack(pady=21)  # Pack the second label with vertical padding

def on_click():
    label.config(text="Button Clicked!")  # Change label text on button click
    label2.config(width=20, height=3, bg="green")  # Resize and change color of label2

button = tk.Button(root, text="Click Me", width=20, height=10, comman=on_click)
button.pack()            # Pack the button with vertical padding
# Run the application
root.mainloop()
