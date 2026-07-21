from tkinter import *
import random

window = Tk()
window.title("Length Converter App")
window.geometry("400x400")
window.config(bg="#FDF6F9")

choices = ["Rock", "Paper", "Scissors"]

title = Label(
    window,
    text="Rock Paper Scissors",
    font=("Comic Sans MS", 18, "bold"),
    bg="#FDF6F9",
    fg="#6D597A"
)
title.pack(pady=15)

user_label = Label(
    window,
    text="Your Choice: ",
    font=("Arial", 11),
    bg="#FDF6F9",
    fg="#5C5470"
)
user_label.pack(pady=5)

computer_label = Label(
    window,
    text="Computer Choice: ",
    font=("Arial", 11),
    bg="#FDF6F9",
    fg="#5C5470"
)
computer_label.pack(pady=5)

result_label = Label(
    window,
    text="Choose an option below!",
    font=("Arial", 12, "bold"),
    bg="#F7D6E0",
    fg="#6D597A",
    width=28,
    height=2
)
result_label.pack(pady=20)

def play(user):
    computer = random.choice(choices)

    user_label.config(text="Your Choice: " + user)
    computer_label.config(text="Computer Choice: " + computer)

    if user == computer:
        result = "It's a Tie!"
    elif (user == "Rock" and computer == "Scissors") or \
         (user == "Paper" and computer == "Rock") or \
         (user == "Scissors" and computer == "Paper"):
        result = "You Win!"
    else:
        result = "Computer Wins!"

    result_label.config(text=result)

Button(
    window,
    text="Rock",
    bg="#FFD6E8",
    fg="#5C5470",
    font=("Arial", 11, "bold"),
    width=18,
    relief="flat",
    command=lambda: play("Rock")
).pack(pady=5)

Button(
    window,
    text="Paper",
    bg="#D8F3DC",
    fg="#5C5470",
    font=("Arial", 11, "bold"),
    width=18,
    relief="flat",
    command=lambda: play("Paper")
).pack(pady=5)

Button(
    window,
    text="Scissors",
    bg="#D6EAF8",
    fg="#5C5470",
    font=("Arial", 11, "bold"),
    width=18,
    relief="flat",
    command=lambda: play("Scissors")
).pack(pady=5)

window.mainloop()