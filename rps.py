import tkinter as tk
import random

# Emoji dictionary
emoji = {
    "ROCK": "🪨",
    "PAPER": "📄",
    "SCISSOR": "✂️"
}

# Function to play game
def play(user_choice):
    com_choice = random.choice(["ROCK", "PAPER", "SCISSOR"])
    result = ""

    if user_choice == com_choice:
        result = "It's a TIE!"
    elif (user_choice == "ROCK" and com_choice == "SCISSOR") or \
         (user_choice == "PAPER" and com_choice == "ROCK") or \
         (user_choice == "SCISSOR" and com_choice == "PAPER"):
        result = "🎉 You WON!"
    else:
        result = "😢 Computer WON!"

    # Update labels with emoji
    user_label.config(text=f"Your Choice: {emoji[user_choice]} {user_choice}")
    comp_label.config(text=f"Computer's Choice: {emoji[com_choice]} {com_choice}")
    result_label.config(text=result)

# Create main window
root = tk.Tk()
root.title("Rock Paper Scissors")
root.geometry("400x400")
root.config(bg="#222")

# Title
title = tk.Label(root, text="Rock Paper Scissors", font=("Arial", 20, "bold"), bg="#222", fg="white")
title.pack(pady=20)

# Buttons
btn_frame = tk.Frame(root, bg="#222")
btn_frame.pack()

rock_btn = tk.Button(btn_frame, text="🪨 ROCK", width=12, height=2, bg="#ff5959", fg="white", font=("Arial", 12, "bold"), command=lambda: play("ROCK"))
rock_btn.grid(row=0, column=0, padx=10)

paper_btn = tk.Button(btn_frame, text="📄 PAPER", width=12, height=2, bg="#59ff59", fg="black", font=("Arial", 12, "bold"), command=lambda: play("PAPER"))
paper_btn.grid(row=0, column=1, padx=10)

scissor_btn = tk.Button(btn_frame, text="✂️ SCISSOR", width=12, height=2, bg="#5959ff", fg="white", font=("Arial", 12, "bold"), command=lambda: play("SCISSOR"))
scissor_btn.grid(row=0, column=2, padx=10)

# Labels for results
user_label = tk.Label(root, text="Your Choice: None", font=("Arial", 16), bg="#222", fg="white")
user_label.pack(pady=10)

comp_label = tk.Label(root, text="Computer's Choice: None", font=("Arial", 16), bg="#222", fg="white")
comp_label.pack(pady=10)

result_label = tk.Label(root, text="", font=("Arial", 18, "bold"), bg="#222", fg="yellow")
result_label.pack(pady=20)

# Run the application
root.mainloop()
