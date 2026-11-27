import tkinter as tk
from tkinter import ttk, messagebox
import random

# Interactive Quiz Game - Python (Tkinter)
# Original question bank converted from the supplied JSON.
QUESTIONS = [{'category': 'General Knowledge', 'difficulty': 'Easy', 'question': 'What is the capital of India?', 'options': ['Mumbai', 'New Delhi', 'Kolkata', 'Chennai'], 'answer': 2, 'explanation': 'New Delhi is the capital of India.'}, {'category': 'General Knowledge', 'difficulty': 'Easy', 'question': 'How many days are there in a leap year?', 'options': ['365', '366', '364', '360'], 'answer': 2, 'explanation': 'A leap year has 366 days.'}, {'category': 'General Knowledge', 'difficulty': 'Medium', 'question': 'Which is the largest ocean on Earth?', 'options': ['Atlantic Ocean', 'Indian Ocean', 'Pacific Ocean', 'Arctic Ocean'], 'answer': 3, 'explanation': 'The Pacific Ocean is the largest.'}, {'category': 'General Knowledge', 'difficulty': 'Medium', 'question': 'Who wrote the Indian national anthem?', 'options': ['Bankim Chandra Chatterjee', 'Rabindranath Tagore', 'Sarojini Naidu', 'Subhas Chandra Bose'], 'answer': 2, 'explanation': 'Rabindranath Tagore wrote Jana Gana Mana.'}, {'category': 'General Knowledge', 'difficulty': 'Hard', 'question': 'Which Article of the Indian Constitution deals with the abolition of untouchability?', 'options': ['Article 14', 'Article 17', 'Article 19', 'Article 21'], 'answer': 2, 'explanation': 'Article 17 abolishes untouchability.'}, {'category': 'General Knowledge', 'difficulty': 'Hard', 'question': 'The headquarters of the International Court of Justice is in which city?', 'options': ['Geneva', 'New York', 'The Hague', 'Vienna'], 'answer': 3, 'explanation': 'The ICJ is based in The Hague, Netherlands.'}, {'category': 'Science', 'difficulty': 'Easy', 'question': 'Which planet is known as the Red Planet?', 'options': ['Venus', 'Mars', 'Jupiter', 'Mercury'], 'answer': 2, 'explanation': 'Mars appears reddish because of iron oxide on its surface.'}, {'category': 'Science', 'difficulty': 'Easy', 'question': 'What is the chemical formula of water?', 'options': ['CO2', 'O2', 'H2O', 'NaCl'], 'answer': 3, 'explanation': 'Water contains two hydrogen atoms and one oxygen atom.'}, {'category': 'Science', 'difficulty': 'Medium', 'question': 'What is the SI unit of electric current?', 'options': ['Volt', 'Ohm', 'Ampere', 'Watt'], 'answer': 3, 'explanation': 'Electric current is measured in amperes.'}, {'category': 'Science', 'difficulty': 'Medium', 'question': 'Which part of a cell contains most of its genetic material?', 'options': ['Nucleus', 'Ribosome', 'Cell membrane', 'Cytoplasm'], 'answer': 1, 'explanation': "The nucleus contains most of a eukaryotic cell's DNA."}, {'category': 'Science', 'difficulty': 'Hard', 'question': 'What is the approximate speed of light in vacuum?', 'options': ['3 × 10^6 m/s', '3 × 10^8 m/s', '3 × 10^10 m/s', '3 × 10^5 m/s'], 'answer': 2, 'explanation': 'The speed of light is approximately 3 × 10^8 metres per second.'}, {'category': 'Science', 'difficulty': 'Hard', 'question': 'Which principle explains the relationship between pressure and volume of a gas at constant temperature?', 'options': ["Charles's law", "Boyle's law", "Ohm's law", "Newton's law"], 'answer': 2, 'explanation': "Boyle's law states that pressure is inversely proportional to volume at constant temperature."}, {'category': 'Sports', 'difficulty': 'Easy', 'question': 'How many players from one team are on the field in a cricket match?', 'options': ['9', '10', '11', '12'], 'answer': 3, 'explanation': 'A cricket team fields 11 players.'}, {'category': 'Sports', 'difficulty': 'Easy', 'question': "Which sport uses the term 'love' for a score of zero?", 'options': ['Football', 'Tennis', 'Hockey', 'Basketball'], 'answer': 2, 'explanation': 'In tennis, zero is called love.'}, {'category': 'Sports', 'difficulty': 'Medium', 'question': 'How many rings are there in the Olympic symbol?', 'options': ['4', '5', '6', '7'], 'answer': 2, 'explanation': 'The Olympic symbol has five interlocking rings.'}, {'category': 'Sports', 'difficulty': 'Medium', 'question': 'The Thomas Cup is associated with which sport?', 'options': ['Tennis', 'Badminton', 'Table tennis', 'Squash'], 'answer': 2, 'explanation': "The Thomas Cup is an international men's team badminton championship."}, {'category': 'Sports', 'difficulty': 'Hard', 'question': 'In which year were the first modern Olympic Games held?', 'options': ['1888', '1892', '1896', '1900'], 'answer': 3, 'explanation': 'The first modern Olympics were held in Athens in 1896.'}, {'category': 'Sports', 'difficulty': 'Hard', 'question': 'How long is a standard marathon?', 'options': ['40 km', '41.5 km', '42.195 km', '43 km'], 'answer': 3, 'explanation': 'A standard marathon is 42.195 kilometres.'}, {'category': 'Movies', 'difficulty': 'Easy', 'question': 'Which fictional school does Harry Potter attend?', 'options': ['Nevermore', 'Hogwarts', "Xavier's School", 'Narnia Academy'], 'answer': 2, 'explanation': 'Harry Potter attends Hogwarts School of Witchcraft and Wizardry.'}, {'category': 'Movies', 'difficulty': 'Easy', 'question': "Which animated movie features the song 'Let It Go'?", 'options': ['Moana', 'Frozen', 'Tangled', 'Coco'], 'answer': 2, 'explanation': "'Let It Go' is from Disney's Frozen."}, {'category': 'Movies', 'difficulty': 'Medium', 'question': 'Which Indian film features the characters Rancho, Farhan, and Raju?', 'options': ['PK', '3 Idiots', 'Dangal', 'Munna Bhai M.B.B.S.'], 'answer': 2, 'explanation': 'Rancho, Farhan, and Raju are the central characters in 3 Idiots.'}, {'category': 'Movies', 'difficulty': 'Medium', 'question': "Who directed the movie 'Inception'?", 'options': ['Steven Spielberg', 'Christopher Nolan', 'James Cameron', 'David Fincher'], 'answer': 2, 'explanation': 'Inception was directed by Christopher Nolan.'}, {'category': 'Movies', 'difficulty': 'Hard', 'question': 'Which film won the first Academy Award for Best Picture?', 'options': ['Wings', 'The Jazz Singer', 'Sunrise', 'Metropolis'], 'answer': 1, 'explanation': 'Wings won the award at the first Academy Awards ceremony.'}, {'category': 'Movies', 'difficulty': 'Hard', 'question': "In the Marvel Cinematic Universe, what is the name of Thor's hammer?", 'options': ['Gungnir', 'Stormbreaker', 'Mjolnir', 'Hofund'], 'answer': 3, 'explanation': "Thor's hammer is called Mjolnir."}]

class QuizGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Interactive Quiz Game")
        self.root.geometry("760x600")
        self.root.minsize(600, 500)
        self.root.configure(bg="#101827")

        self.questions = []
        self.current = 0
        self.score = 0
        self.answered = False

        self.card = tk.Frame(root, bg="#1c293b", padx=32, pady=28)
        self.card.pack(fill="both", expand=True, padx=24, pady=24)

        self.show_start_screen()

    def clear_card(self):
        for widget in self.card.winfo_children():
            widget.destroy()

    def make_label(self, text, size=13, color="#f4f7fb", bold=False):
        return tk.Label(
            self.card, text=text, bg="#1c293b", fg=color,
            font=("Arial", size, "bold" if bold else "normal"),
            wraplength=650, justify="center"
        )

    def make_button(self, text, command, color="#6c8cff"):
        return tk.Button(
            self.card, text=text, command=command,
            bg=color, fg="white", activebackground=color,
            activeforeground="white", font=("Arial", 12, "bold"),
            relief="flat", padx=14, pady=10, cursor="hand2"
        )

    def show_start_screen(self):
        self.clear_card()
        self.make_label("🧠 Interactive Quiz Game", 27, bold=True).pack(pady=(18, 8))
        self.make_label(
            "Test your knowledge, learn something new, and track your score!",
            12, "#aebbd0"
        ).pack(pady=(0, 25))

        self.make_label("Choose category", 12, "#aebbd0").pack(anchor="w")
        self.category_var = tk.StringVar(value="All Categories")
        categories = ["All Categories"] + sorted({q["category"] for q in QUESTIONS})
        ttk.Combobox(
            self.card, textvariable=self.category_var, values=categories,
            state="readonly", font=("Arial", 12)
        ).pack(fill="x", pady=(6, 18), ipady=5)

        self.make_label("Choose difficulty", 12, "#aebbd0").pack(anchor="w")
        self.difficulty_var = tk.StringVar(value="All Levels")
        ttk.Combobox(
            self.card, textvariable=self.difficulty_var,
            values=["All Levels", "Easy", "Medium", "Hard"],
            state="readonly", font=("Arial", 12)
        ).pack(fill="x", pady=(6, 22), ipady=5)

        self.make_button("Start Quiz", self.start_quiz).pack(fill="x", pady=8)
        self.make_label("24 questions • General Knowledge • Science • Sports • Movies",
                        10, "#aebbd0").pack(pady=18)

    def start_quiz(self):
        category = self.category_var.get()
        difficulty = self.difficulty_var.get()
        self.questions = [
            q for q in QUESTIONS
            if (category == "All Categories" or q["category"] == category)
            and (difficulty == "All Levels" or q["difficulty"] == difficulty)
        ]
        if not self.questions:
            messagebox.showwarning("No questions", "No questions match your selection.")
            return
        random.shuffle(self.questions)
        self.current = 0
        self.score = 0
        self.show_question()

    def show_question(self):
        self.answered = False
        self.clear_card()
        q = self.questions[self.current]

        top = tk.Frame(self.card, bg="#1c293b")
        top.pack(fill="x", pady=(0, 12))
        tk.Label(top, text=f"Question {self.current + 1} of {len(self.questions)}",
                 bg="#1c293b", fg="#aebbd0", font=("Arial", 11)).pack(side="left")
        tk.Label(top, text=f"Score: {self.score}", bg="#1c293b", fg="#aebbd0",
                 font=("Arial", 11)).pack(side="right")

        self.make_label(f'{q["category"]}  •  {q["difficulty"]}',
                        11, "#aebbd0").pack(pady=(8, 18))
        self.make_label(q["question"], 19, bold=True).pack(pady=(0, 22))

        self.option_buttons = []
        for index, option in enumerate(q["options"], start=1):
            button = tk.Button(
                self.card, text=f"{chr(64 + index)}. {option}",
                command=lambda i=index: self.check_answer(i),
                bg="#26364d", fg="#f4f7fb", activebackground="#344966",
                activeforeground="white", font=("Arial", 12),
                relief="flat", anchor="w", padx=16, pady=12, cursor="hand2"
            )
            button.pack(fill="x", pady=5)
            self.option_buttons.append(button)

        self.feedback = self.make_label("", 12, "#aebbd0")
        self.feedback.pack(pady=14)
        self.next_button = self.make_button("Next Question →", self.next_question)
        self.next_button.pack(fill="x", pady=(4, 0))
        self.next_button.pack_forget()

    def check_answer(self, selected):
        if self.answered:
            return
        self.answered = True
        q = self.questions[self.current]
        correct = q["answer"]  # Answers in the supplied data are numbered 1 to 4.

        for i, button in enumerate(self.option_buttons, start=1):
            button.config(state="disabled")
            if i == correct:
                button.config(bg="#176044")
            elif i == selected:
                button.config(bg="#743344")

        if selected == correct:
            self.score += 1
            message = "Correct! ✓"
            color = "#55e0a7"
        else:
            message = f"Incorrect. The correct answer is: {q['options'][correct - 1]}"
            color = "#ff8795"

        self.feedback.config(
            text=f"{message}\n{q['explanation']}", fg=color
        )
        self.next_button.config(
            text="See Results" if self.current == len(self.questions) - 1
            else "Next Question →"
        )
        self.next_button.pack(fill="x", pady=(4, 0))

    def next_question(self):
        self.current += 1
        if self.current < len(self.questions):
            self.show_question()
        else:
            self.show_result()

    def show_result(self):
        self.clear_card()
        total = len(self.questions)
        percentage = round((self.score / total) * 100)
        self.make_label("Quiz Completed! 🎉", 27, bold=True).pack(pady=(50, 16))
        self.make_label(f"{self.score} / {total}", 42, "#6c8cff", bold=True).pack(pady=10)
        self.make_label(f"You scored {percentage}%", 16, "#aebbd0").pack(pady=8)

        if percentage >= 80:
            message = "Excellent work!"
        elif percentage >= 50:
            message = "Good effort! Keep practising."
        else:
            message = "Keep learning. You can do better!"
        self.make_label(message, 19, bold=True).pack(pady=14)
        self.make_button("Play Again", self.show_start_screen).pack(fill="x", pady=22)


if __name__ == "__main__":
    root = tk.Tk()
    app = QuizGame(root)
    root.mainloop()
