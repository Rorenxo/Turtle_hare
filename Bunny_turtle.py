import tkinter as tk
from PIL import Image, ImageTk
import random


# Game Variables
bunny_pos = 0
turtle_pos = 0
goal = 300
bunny_speed_base = 20
turtle_speed_base = 5
race_running = False

# GUI Elements
root = None
canvas = None
bunny_img = None
turtle_img = None
bg_img = None
bunny_canvas_id = None
turtle_canvas_id = None
status_label = None
start_button = None

# Game Logic
def start_race():
    global bunny_pos, turtle_pos, turtle_speed_base, race_running
    bunny_pos = 0
    turtle_pos = 0
    turtle_speed_base = 5
    race_running = True
    start_button.config(state=tk.DISABLED)
    status_label.config(text="Race started!")
    update_race()

def update_race():
    global bunny_pos, turtle_pos, turtle_speed_base, race_running

    if not race_running:
        return

    if bunny_pos < goal and turtle_pos < goal:
        bunny_move = character_speed("bunny")
        turtle_move = character_speed("turtle")

        turtle_speed_base += 0.5

        bunny_pos += bunny_move
        turtle_pos += turtle_move

        update_positions()
        root.after(500, update_race)
    else:
        race_running = False
        check_winner()

def character_speed(character):
    if character == "bunny":
        if random.random() < 0.3:
            status_label.config(text="Bunny: Zzz....")
            canvas.itemconfig(bunny_canvas_id, image=sleeping_bunny_img)
            return 0
        else:
            status_label.config(text="")
            canvas.itemconfig(bunny_canvas_id, image=bunny_img)
            return bunny_speed_base
    elif character == "turtle":
        return turtle_speed_base + random.uniform(1, 3)
    return 0

def update_positions():
    canvas_width = max(500, canvas.winfo_width())
    left_margin = 50
    right_margin = 50
    track_length = canvas_width - left_margin - right_margin

    if bunny_canvas_id:
        x = left_margin + (bunny_pos / goal) * track_length
        canvas.coords(bunny_canvas_id, x, int(canvas.winfo_height() * 0.80))
    if turtle_canvas_id:
        x = left_margin + (turtle_pos / goal) * track_length
        canvas.coords(turtle_canvas_id, x, int(canvas.winfo_height() * 0.85))

def check_winner():
    if bunny_pos >= goal and turtle_pos >= goal:
        status_label.config(text="It's ATAY")
    elif turtle_pos >= goal:
        status_label.config(text="turtle wins!")
    elif bunny_pos >= goal:
        status_label.config(text="bunny wins!")
    start_button.config(state=tk.NORMAL)

# GUI Setup
def main():
    global root, canvas, bunny_img, turtle_img,  sleeping_bunny_img, bg_img
    global bunny_canvas_id, turtle_canvas_id, status_label, start_button

    root = tk.Tk()
    root.title("Bunny and Turtle Race")
    
    
    
    screen_width = root.winfo_screenwidth()   
    screen_height = root.winfo_screenheight() 
    root.geometry(f"{screen_width}x{screen_height}")
    
    title_label = tk.Label(root,text="BUNNY VS TURTLE RACE",font=("Arial", 30, "bold"),fg="green")
    title_label.pack(pady=10)
    title_label = tk.Label(root,text="By: Paulin' Codin'",font=("Arial", 15,))
    title_label.pack(pady=5)

    canvas = tk.Canvas(root, width=screen_width, height=int(screen_height * 0.6))
    canvas.pack(pady=20)

    bg_raw = Image.open("images/bgtree.jpg")
    bg_raw = bg_raw.resize((screen_width, int(screen_height * 0.6)), Image.LANCZOS) 
    bg_img = ImageTk.PhotoImage(bg_raw)
    canvas.create_image(0, 0, anchor=tk.NW, image=bg_img)

    bunny_raw = Image.open("images/bunny.png")
    bunny_raw = bunny_raw.resize((100, 90), Image.LANCZOS)
    bunny_img = ImageTk.PhotoImage(bunny_raw)
    
    
    sleep_bunny_raw = Image.open("images/SLEEPINGBUNNY.png")
    sleep_bunny_raw = sleep_bunny_raw.resize((100, 90), Image.LANCZOS)
    sleeping_bunny_img = ImageTk.PhotoImage(sleep_bunny_raw)

    turtle_raw = Image.open("images/turtle.png")
    turtle_raw = turtle_raw.resize((100, 90), Image.LANCZOS)
    turtle_img = ImageTk.PhotoImage(turtle_raw)
    

    bunny_canvas_id = canvas.create_image(0, 0, image=bunny_img)
    turtle_canvas_id = canvas.create_image(0, 0, image=turtle_img)

    status_label = tk.Label(root, text="Click Start Race to begin!", font=("Arial", 15, "bold"))
    status_label.pack(pady=10)

    start_button = tk.Button(root,text="Start Race",font=("Arial", 20, "bold"),bg="green",fg="white",width=20,height=3,command=start_race)
    start_button.pack(pady=10)

    root.mainloop()

if __name__ == "__main__":
    main()
