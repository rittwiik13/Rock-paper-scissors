import tkinter as tk
import random

# Game logic
def play(choice):
    options = ["Rock", "Paper", "Scissors"]
    computer = random.choice(options)
    result = ""

    if choice == computer:
        result = "It's a Tie!"
    elif (choice == "Rock" and computer == "Scissors") or \
         (choice == "Paper" and computer == "Rock") or \
         (choice == "Scissors" and computer == "Paper"):
        result = "You Win!"
    else:
        result = "You Lose!"

    player_choice.set(f"You chose: {choice}")
    computer_choice.set(f"Computer chose: {computer}")
    game_result.set(result)

# GUI Setup
root = tk.Tk()
root.title("Rock Paper Scissors")
root.geometry("400x400")
root.resizable(False, False)
root.config(bg="#f0f0f0")

# Title
tk.Label(root, text="Rock Paper Scissors", font=("Arial", 20, "bold"), bg="#f0f0f0").pack(pady=20)

# Result Labels
player_choice = tk.StringVar()
computer_choice = tk.StringVar()
game_result = tk.StringVar()

tk.Label(root, textvariable=player_choice, font=("Arial", 14), bg="#f0f0f0").pack()
tk.Label(root, textvariable=computer_choice, font=("Arial", 14), bg="#f0f0f0").pack()
tk.Label(root, textvariable=game_result, font=("Arial", 16, "bold"), fg="blue", bg="#f0f0f0").pack(pady=10)

# Buttons Frame
frame = tk.Frame(root, bg="#f0f0f0")
frame.pack(pady=20)

# Buttons
for option in ["Rock", "Paper", "Scissors"]:
    tk.Button(frame, text=option, font=("Arial", 14), width=10, 
              command=lambda opt=option: play(opt)).pack(side="left", padx=10)

# Run the app
root.mainloop()