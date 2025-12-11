

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np


questions = []
answers = []
with open("faqs.txt", "r", encoding="utf-8") as f:
    lines = f.readlines()
    for line in lines:
        if "|" in line:
            q, a = line.split("|", 1)   
            questions.append(q.strip())
            answers.append(a.strip())


vectorizer = TfidfVectorizer()
question_vectors = vectorizer.fit_transform(questions)  


print("FAQ Chatbot ready. Type 'exit' to quit.")
while True:
    user_input = input("\nYou: ").strip()
    if user_input.lower() in ["exit", "quit"]:
        print("Bot: Goodbye!")
        break
    if user_input == "":
        print("Bot: Please type a question (or 'exit' to quit).")
        continue

    
    user_vec = vectorizer.transform([user_input]) 

    
    sims = cosine_similarity(user_vec, question_vectors)[0]  

    
    best_idx = int(np.argmax(sims))
    best_score = sims[best_idx]

   
    if best_score < 0.2:
        print("Bot: Sorry, I don't know the answer to that. Try asking differently.")
    else:
        print("Bot:", answers[best_idx])
        print("(Confidence:", round(float(best_score), 2), ")")
