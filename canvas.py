import tkinter as tk

root = tk.Tk()
root.title("Simple GUI")          # Set window title
root.geometry("500x500")          # Set window size (lowercase 'x')

# Create a canvas inside the window
canvas = tk.Canvas(root, width=500, height=500, bg="gray")
label = tk.Label(canvas, text="Item 1", font=("Arial", 17), bg="yellow", width=5, height=5)
label2 = tk.Label(canvas, text="Item 1", font=("Arial", 17), bg="green", width=5, height=5)
canvas.pack()

canvas.create_window(50, 50, window=label)  # Center the label in the canvas. First two args are x and y coordinates.
canvas.create_window(51, 51, window=label2)  # Center the label in the canvas. First two args are x and y coordinates.

root.mainloop()
