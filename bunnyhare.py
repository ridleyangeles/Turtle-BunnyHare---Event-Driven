import tkinter as tk
from PIL import Image, ImageTk, ImageOps
import random

# === CONFIG ===
GOAL = 100
TURTLE_SPEED = 3
BUNNY_SPEED = 5


class RaceGame:
    def __init__(self, root):
        self.root = root
        self.root.title("🐢 TURTLE vs 🐇 BUNNY RACE")
        self.root.geometry("700x500")
        self.root.configure(bg="#f9f6f1")

        # Title
        self.title_label = tk.Label(root, text="🐢 TURTLE vs 🐇 BUNNY RACE", 
                                    font=("Arial", 20, "bold"), bg="#f9f6f1", fg="#2f4f4f")
        self.title_label.pack(pady=10)

        # Canvas
        self.canvas = tk.Canvas(root, width=650, height=250, highlightthickness=0)
        self.canvas.pack(pady=15)

        # 🖼️ Load & Zoom Background Image
        bg_image = Image.open("bg.png")

        zoom_scale = 1.3  # 🔥 Adjust zoom here (1.0 = normal, 1.3 = zoomed in)
        new_width = int(bg_image.width * zoom_scale)
        new_height = int(bg_image.height * zoom_scale)
        bg_image = bg_image.resize((new_width, new_height))

        # Center crop para fit pa rin sa canvas
        left = (new_width - 650) / 2
        top = (new_height - 250) / 2
        right = left + 650
        bottom = top + 250
        bg_image = bg_image.crop((left, top, right, bottom))

        self.bg_photo = ImageTk.PhotoImage(bg_image)
        self.bg = self.canvas.create_image(0, 0, image=self.bg_photo, anchor="nw")

        # Finish line
        self.canvas.create_line(600, 0, 600, 250, fill="#ffffff", width=4, dash=(4, 4))
        self.canvas.create_text(620, 125, text="🏁", font=("Arial", 20))

        # 🐢 Turtle image (lowered Y to 180)
        turtle_img = Image.open("turtlr.png").resize((60, 60))
        turtle_img = ImageOps.mirror(turtle_img)
        self.turtle_photo = ImageTk.PhotoImage(turtle_img)
        self.turtle_icon = self.canvas.create_image(50, 180, image=self.turtle_photo)

        # 🐇 Bunny image (lowered Y to 200)
        bunny_img = Image.open("rabbit.png").resize((60, 60))
        self.bunny_photo = ImageTk.PhotoImage(bunny_img)
        self.bunny_icon = self.canvas.create_image(50, 200, image=self.bunny_photo)

        # Info Label
        self.info = tk.Label(root, text="Click 'Start Race' to begin!", font=("Arial", 14), bg="#f9f6f1")
        self.info.pack()

        # Buttons Frame
        self.btn_frame = tk.Frame(root, bg="#f9f6f1")
        self.btn_frame.pack(pady=15)

        # Start Button
        self.start_btn = tk.Button(self.btn_frame, text="🏁 Start Race", font=("Arial", 14, "bold"),
                                   bg="#1d7a3a", fg="white", activebackground="#83c14b",
                                   command=self.start_race)
        self.start_btn.grid(row=0, column=0, padx=10)

        # Retry Button
        self.retry_btn = tk.Button(self.btn_frame, text="🔄 Retry", font=("Arial", 14, "bold"),
                                   bg="#3a6ea5", fg="white", activebackground="#5fa8d3",
                                   command=self.reset_game)
        self.retry_btn.grid(row=0, column=1, padx=10)
        self.retry_btn.grid_remove()

        # Initialize Positions
        self.turtle_pos = 0
        self.bunny_pos = 0
        self.running = False

    def start_race(self):
        if not self.running:
            self.running = True
            self.retry_btn.grid_remove()
            self.turtle_pos = 0
            self.bunny_pos = 0
            self.info.config(text="🐢 TURTLE vs 🐇 BUNNY RACE START!")
            self.canvas.coords(self.turtle_icon, 50, 180)
            self.canvas.coords(self.bunny_icon, 50, 200)
            self.animate_race()

    def animate_race(self):
        if self.turtle_pos < GOAL and self.bunny_pos < GOAL:
            self.turtle_pos += TURTLE_SPEED + random.choice([0, 1])
            if random.random() < 0.4:
                self.info.config(text="🐇 Bunny stopped to rest...")
            else:
                self.bunny_pos += BUNNY_SPEED

            # Move Racers (Y values lowered)
            self.canvas.coords(self.turtle_icon, 50 + self.turtle_pos * 5, 180)
            self.canvas.coords(self.bunny_icon, 50 + self.bunny_pos * 5, 200)

            # Collision
            if abs(self.turtle_pos - self.bunny_pos) <= 1 and self.turtle_pos > 0:
                self.info.config(text="💥 They bumped into each other!")

            self.root.after(400, self.animate_race)
        else:
            self.finish_race()

    def finish_race(self):
        self.running = False
        if self.turtle_pos >= GOAL and self.bunny_pos >= GOAL:
            winner = "It's a TIE!"
        elif self.turtle_pos >= GOAL:
            winner = "🐢 TURTLE WINS!"
        else:
            winner = "🐇 BUNNY WINS!"
        self.info.config(
            text=f"🏁 FINISH LINE 🏁\nTurtle: {self.turtle_pos} | Bunny: {self.bunny_pos}\n{winner}"
        )
        self.retry_btn.grid()

    def reset_game(self):
        self.info.config(text="Resetting track... ⏳")
        self.running = False

        def animate_reset(x):
            if x > 50:
                self.canvas.coords(self.turtle_icon, x, 180)
                self.canvas.coords(self.bunny_icon, x, 200)
                self.root.after(15, lambda: animate_reset(x - 10))
            else:
                self.info.config(text="Click 'Start Race' to begin again!")
                self.retry_btn.grid_remove()
                self.turtle_pos = 0
                self.bunny_pos = 0

        current_x_turtle = self.canvas.coords(self.turtle_icon)[0]
        animate_reset(current_x_turtle)


if __name__ == "__main__":
    root = tk.Tk()
    RaceGame(root)
    root.mainloop()
