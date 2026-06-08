import tkinter as tk
from tkinter import messagebox
import random

words = ["python", "apple", "robot", "house", "music"]

word = ""
guessed = []
attempts = 6

def new_game():
    global word, guessed, attempts

    word = random.choice(words)
    guessed = ["_"] * len(word)
    attempts = 6

    word_label.config(text=" ".join(guessed))
    attempts_label.config(text=f"Attempts Left: {attempts}")
    result_label.config(text="")
    guess_btn.config(state="normal")

def guess_letter():
    global attempts

    letter = entry.get().lower()
    entry.delete(0, tk.END)

    if len(letter) != 1:
        messagebox.showwarning("Warning", "Enter one letter only!")
        return

    if letter in word:
        for i in range(len(word)):
            if word[i] == letter:
                guessed[i] = letter
    else:
        attempts -= 1

    word_label.config(text=" ".join(guessed))
    attempts_label.config(text=f"Attempts Left: {attempts}")

    if "_" not in guessed:
        result_label.config(text="🎉 You Won!")
        guess_btn.config(state="disabled")

    elif attempts == 0:
        result_label.config(text=f"❌ Word was: {word}")
        guess_btn.config(state="disabled")

root = tk.Tk()
root.title("Hangman Game")
root.geometry("450x350")
root.configure(bg="#1e1e1e")

tk.Label(root,
         text="🎮 Hangman Game",
         font=("Arial", 20, "bold"),
         bg="#1e1e1e",
         fg="white").pack(pady=10)

word_label = tk.Label(root,
                      font=("Arial", 22),
                      bg="#1e1e1e",
                      fg="cyan")
word_label.pack(pady=10)

attempts_label = tk.Label(root,
                          bg="#1e1e1e",
                          fg="white",
                          font=("Arial", 12))
attempts_label.pack()

entry = tk.Entry(root, font=("Arial", 14))
entry.pack(pady=10)

guess_btn = tk.Button(root,
                      text="Guess",
                      command=guess_letter,
                      bg="green",
                      fg="white")
guess_btn.pack()

result_label = tk.Label(root,
                        font=("Arial", 14),
                        bg="#1e1e1e",
                        fg="yellow")
result_label.pack(pady=10)

tk.Button(root,
          text="Restart",
          command=new_game,
          bg="orange").pack(pady=5)

tk.Button(root,
          text="Exit",
          command=root.destroy,
          bg="red",
          fg="white").pack()

new_game()
messagebox.showinfo("Welcome", "Welcome to Hangman Game!")

root.mainloop()