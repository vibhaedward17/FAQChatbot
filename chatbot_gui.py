import tkinter as tk
from fuzzywuzzy import process
import os


if not os.path.exists("faqs.txt"):
    print("Error: faqs.txt not found! Make sure it is in the same folder as chatbot_gui.py")
    exit()


def load_faqs():
    faqs = {}
    with open("faqs.txt", "r", encoding="utf-8") as f:
        for line in f:
            if "|" in line:
                question, answer = line.strip().split("|", 1)
                faqs[question.strip().lower()] = answer.strip()
    return faqs

faqs = load_faqs()
questions = list(faqs.keys())



def find_answer(user_input):
    user_input = user_input.lower().strip()

    best_match, score = process.extractOne(user_input, questions)

    if score >= 60:  # matching threshold
        return faqs[best_match]
    else:
        return "Sorry, I don't understand that."



def get_response():
    user_input = entry.get().strip()
    entry.delete(0, tk.END)

    
    if user_input.lower() in ["exit", "quit", "close", "bye"]:
        root.destroy()
        return

    
    response = find_answer(user_input)

    
    chat_area.config(state=tk.NORMAL)
    chat_area.insert(tk.END, "You: " + user_input + "\n")
    chat_area.insert(tk.END, "Bot: " + response + "\n\n")
    chat_area.config(state=tk.DISABLED)
    chat_area.see(tk.END)



root = tk.Tk()
root.title("FAQ Chatbot")

chat_area = tk.Text(root, width=50, height=20, state=tk.DISABLED)
chat_area.pack(pady=10)

entry = tk.Entry(root, width=40)
entry.pack(side=tk.LEFT, padx=10)
entry.bind("<Return>", lambda event: get_response())

send_btn = tk.Button(root, text="Send", command=get_response)
send_btn.pack(side=tk.LEFT)

root.mainloop()

