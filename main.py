import tkinter as tk
import random
from PIL import Image, ImageTk

# Game setup
choices = ["Rock", "Paper", "Scissors"]
user_score = 0
comp_score = 0
winning_score = 5

# window setup
root = tk.Tk()
root.title("Rochambeau")
root.geometry("900x600")
root.config(bg="#2c3e50")

# Load images
rock_img = ImageTk.PhotoImage(Image.open("images/rock.png").resize((150, 150)))
paper_img = ImageTk.PhotoImage(Image.open("images/paper.png").resize((150, 150)))
scissors_img = ImageTk.PhotoImage(Image.open("images/scissors.png").resize((150, 150)))

image_dict = {"Rock": rock_img, "Paper": paper_img, "Scissors": scissors_img}

# Frames
top_frame = tk.Frame(root, bg="#2c3e50")
top_frame.pack(pady=20)

board_frame = tk.Frame(root, bg="#2c3e50")
board_frame.pack(pady=20, expand=True)

btn_frame = tk.Frame(root, bg="#2c3e50")
btn_frame.pack(pady=20)

# Title
title_label = tk.Label(top_frame, text="Rock Paper Scissors", 
    font=("Arial", 28, "bold"), bg="#2c3e50", fg="#ecf0f1")
title_label.pack()

# User side
user_label = tk.Label(board_frame, text="You", font=("Arial", 20, "bold"), fg="#3498db", bg="#2c3e50")
user_label.grid(row=0, column=0, pady=10)

user_img_label = tk.Label(board_frame, bg="#2c3e50")
user_img_label.grid(row=1, column=0, padx=40)

user_score_label = tk.Label(board_frame, text="Score: 0", font=("Arial", 16), fg="#ecf0f1", bg="#2c3e50")
user_score_label.grid(row=2, column=0, pady=10)

# Result in the middle
result_label = tk.Label(board_frame, text="Make your choice!", font=("Arial", 18), fg="#f1c40f", bg="#2c3e50")
result_label.grid(row=1, column=1, padx=40)

# Computer side
comp_label = tk.Label(board_frame, text="Computer", font=("Arial", 20, "bold"), fg="#e74c3c", bg="#2c3e50")
comp_label.grid(row=0, column=2, pady=10)

comp_img_label = tk.Label(board_frame, bg="#2c3e50")
comp_img_label.grid(row=1, column=2, padx=40)

comp_score_label = tk.Label(board_frame, text="Score: 0", font=("Arial", 16), fg="#ecf0f1", bg="#2c3e50")
comp_score_label.grid(row=2, column=2, pady=10)

# Game logic
def play(user_choice):
    global user_score, comp_score

    if user_score >= winning_score or comp_score >= winning_score:
        return

    comp_choice = random.choice(choices)

    # Update images
    user_img_label.config(image=image_dict[user_choice])
    comp_img_label.config(image=image_dict[comp_choice])

    # Decide winner
    if user_choice == comp_choice:
        result = "It's a Tie!"
    elif (user_choice == "Rock" and comp_choice == "Scissors") or \
         (user_choice == "Paper" and comp_choice == "Rock") or \
         (user_choice == "Scissors" and comp_choice == "Paper"):
        result = "You Win this round!"
        user_score += 1
    else:
        result = "Computer Wins this round!"
        comp_score += 1

    result_label.config(text=result)

    # Update scores
    user_score_label.config(text=f"Score: {user_score}")
    comp_score_label.config(text=f"Score: {comp_score}")

    if user_score >= winning_score:
        result_label.config(text="🎉 Congratulations! You won the match!", fg="#2ecc71")
        disable_buttons()
    elif comp_score >= winning_score:
        result_label.config(text="😞 Computer wins the match!", fg="#e74c3c")
        disable_buttons()

def disable_buttons():
    rock_btn.config(state="disabled")
    paper_btn.config(state="disabled")
    scissors_btn.config(state="disabled")
    play_again_btn.config(state="normal")

def reset_game():
    global user_score, comp_score
    user_score = 0
    comp_score = 0
    user_img_label.config(image="")
    comp_img_label.config(image="")
    user_score_label.config(text="Score: 0")
    comp_score_label.config(text="Score: 0")
    result_label.config(text="Make your choice!", fg="#f1c40f")
    rock_btn.config(state="normal")
    paper_btn.config(state="normal")
    scissors_btn.config(state="normal")
    play_again_btn.config(state="disabled")

# Buttons below
rock_btn = tk.Button(btn_frame, text="Rock", font=("Arial", 14), width=12, bg="#34495e", fg="white",
                     command=lambda: play("Rock"))
rock_btn.grid(row=0, column=0, padx=15, pady=10)

paper_btn = tk.Button(btn_frame, text="Paper", font=("Arial", 14), width=12, bg="#34495e", fg="white",
                      command=lambda: play("Paper"))
paper_btn.grid(row=0, column=1, padx=15, pady=10)

scissors_btn = tk.Button(btn_frame, text="Scissors", font=("Arial", 14), width=12, bg="#34495e", fg="white",
                         command=lambda: play("Scissors"))
scissors_btn.grid(row=0, column=2, padx=15, pady=10)

play_again_btn = tk.Button(root, text="Play Again", font=("Arial", 14), bg="#9b59b6", fg="white",
                           width=20, state="disabled", command=reset_game)
play_again_btn.pack(pady=20)

root.mainloop()
