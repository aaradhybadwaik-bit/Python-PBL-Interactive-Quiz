import streamlit as st
import random

# Interactive Quiz Game - Streamlit Web Version
QUESTIONS = [
    {'category': 'General Knowledge', 'difficulty': 'Easy', 'question': 'What is the capital of India?', 'options': ['Mumbai', 'New Delhi', 'Kolkata', 'Chennai'], 'answer': 2, 'explanation': 'New Delhi is the capital of India.'},
    {'category': 'General Knowledge', 'difficulty': 'Easy', 'question': 'How many days are there in a leap year?', 'options': ['365', '366', '364', '360'], 'answer': 2, 'explanation': 'A leap year has 366 days.'},
    {'category': 'General Knowledge', 'difficulty': 'Medium', 'question': 'Which is the largest ocean on Earth?', 'options': ['Atlantic Ocean', 'Indian Ocean', 'Pacific Ocean', 'Arctic Ocean'], 'answer': 3, 'explanation': 'The Pacific Ocean is the largest.'},
    {'category': 'General Knowledge', 'difficulty': 'Medium', 'question': 'Who wrote the Indian national anthem?', 'options': ['Bankim Chandra Chatterjee', 'Rabindranath Tagore', 'Sarojini Naidu', 'Subhas Chandra Bose'], 'answer': 2, 'explanation': 'Rabindranath Tagore wrote Jana Gana Mana.'},
    {'category': 'General Knowledge', 'difficulty': 'Hard', 'question': 'Which Article of the Indian Constitution deals with the abolition of untouchability?', 'options': ['Article 14', 'Article 17', 'Article 19', 'Article 21'], 'answer': 2, 'explanation': 'Article 17 abolishes untouchability.'},
    {'category': 'General Knowledge', 'difficulty': 'Hard', 'question': 'The headquarters of the International Court of Justice is in which city?', 'options': ['Geneva', 'New York', 'The Hague', 'Vienna'], 'answer': 3, 'explanation': 'The ICJ is based in The Hague, Netherlands.'},
    {'category': 'Science', 'difficulty': 'Easy', 'question': 'Which planet is known as the Red Planet?', 'options': ['Venus', 'Mars', 'Jupiter', 'Mercury'], 'answer': 2, 'explanation': 'Mars appears reddish because of iron oxide on its surface.'},
    {'category': 'Science', 'difficulty': 'Easy', 'question': 'What is the chemical formula of water?', 'options': ['CO2', 'O2', 'H2O', 'NaCl'], 'answer': 3, 'explanation': 'Water contains two hydrogen atoms and one oxygen atom.'},
    {'category': 'Science', 'difficulty': 'Medium', 'question': 'What is the SI unit of electric current?', 'options': ['Volt', 'Ohm', 'Ampere', 'Watt'], 'answer': 3, 'explanation': 'Electric current is measured in amperes.'},
    {'category': 'Science', 'difficulty': 'Medium', 'question': 'Which part of a cell contains most of its genetic material?', 'options': ['Nucleus', 'Ribosome', 'Cell membrane', 'Cytoplasm'], 'answer': 1, 'explanation': "The nucleus contains most of a eukaryotic cell's DNA."},
    {'category': 'Science', 'difficulty': 'Hard', 'question': 'What is the approximate speed of light in vacuum?', 'options': ['3 × 10^6 m/s', '3 × 10^8 m/s', '3 × 10^10 m/s', '3 × 10^5 m/s'], 'answer': 2, 'explanation': 'The speed of light is approximately 3 × 10^8 metres per second.'},
    {'category': 'Science', 'difficulty': 'Hard', 'question': 'Which principle explains the relationship between pressure and volume of a gas at constant temperature?', 'options': ["Charles's law", "Boyle's law", "Ohm's law", "Newton's law"], 'answer': 2, 'explanation': "Boyle's law states that pressure is inversely proportional to volume at constant temperature."},
    {'category': 'Sports', 'difficulty': 'Easy', 'question': 'How many players from one team are on the field in a cricket match?', 'options': ['9', '10', '11', '12'], 'answer': 3, 'explanation': 'A cricket team fields 11 players.'},
    {'category': 'Sports', 'difficulty': 'Easy', 'question': "Which sport uses the term 'love' for a score of zero?", 'options': ['Football', 'Tennis', 'Hockey', 'Basketball'], 'answer': 2, 'explanation': 'In tennis, zero is called love.'},
    {'category': 'Sports', 'difficulty': 'Medium', 'question': 'How many rings are there in the Olympic symbol?', 'options': ['4', '5', '6', '7'], 'answer': 2, 'explanation': 'The Olympic symbol has five interlocking rings.'},
    {'category': 'Sports', 'difficulty': 'Medium', 'question': 'The Thomas Cup is associated with which sport?', 'options': ['Tennis', 'Badminton', 'Table tennis', 'Squash'], 'answer': 2, 'explanation': "The Thomas Cup is an international men's team badminton championship."},
    {'category': 'Sports', 'difficulty': 'Hard', 'question': 'In which year were the first modern Olympic Games held?', 'options': ['1888', '1892', '1896', '1900'], 'answer': 3, 'explanation': 'The first modern Olympics were held in Athens in 1896.'},
    {'category': 'Sports', 'difficulty': 'Hard', 'question': 'How long is a standard marathon?', 'options': ['40 km', '41.5 km', '42.195 km', '43 km'], 'answer': 3, 'explanation': 'A standard marathon is 42.195 kilometres.'},
    {'category': 'Movies', 'difficulty': 'Easy', 'question': 'Which fictional school does Harry Potter attend?', 'options': ['Nevermore', 'Hogwarts', "Xavier's School", 'Narnia Academy'], 'answer': 2, 'explanation': 'Harry Potter attends Hogwarts School of Witchcraft and Wizardry.'},
    {'category': 'Movies', 'difficulty': 'Easy', 'question': "Which animated movie features the song 'Let It Go'?", 'options': ['Moana', 'Frozen', 'Tangled', 'Coco'], 'answer': 2, 'explanation': "'Let It Go' is from Disney's Frozen."},
    {'category': 'Movies', 'difficulty': 'Medium', 'question': 'Which Indian film features the characters Rancho, Farhan, and Raju?', 'options': ['PK', '3 Idiots', 'Dangal', 'Munna Bhai M.B.B.S.'], 'answer': 2, 'explanation': 'Rancho, Farhan, and Raju are the central characters in 3 Idiots.'},
    {'category': 'Movies', 'difficulty': 'Medium', 'question': "Who directed the movie 'Inception'?", 'options': ['Steven Spielberg', 'Christopher Nolan', 'James Cameron', 'David Fincher'], 'answer': 2, 'explanation': 'Inception was directed by Christopher Nolan.'},
    {'category': 'Movies', 'difficulty': 'Hard', 'question': 'Which film won the first Academy Award for Best Picture?', 'options': ['Wings', 'The Jazz Singer', 'Sunrise', 'Metropolis'], 'answer': 1, 'explanation': 'Wings won the award at the first Academy Awards ceremony.'},
    {'category': 'Movies', 'difficulty': 'Hard', 'question': "In the Marvel Cinematic Universe, what is the name of Thor's hammer?", 'options': ['Gungnir', 'Stormbreaker', 'Mjolnir', 'Hofund'], 'answer': 3, 'explanation': "Thor's hammer is called Mjolnir."}
]

st.set_page_config(page_title="Interactive Quiz Game", page_icon="🧠", layout="centered")

st.markdown("""
<style>
.stApp { background-color: #101827; color: #f4f7fb; }
.block-container { max-width: 850px; padding-top: 2rem; }
.quiz-card { background: #1c293b; padding: 1.5rem; border-radius: 16px; }
</style>
""", unsafe_allow_html=True)

st.title("🧠 Interactive Quiz Game")
st.caption("Test your knowledge, learn something new, and track your score!")

def reset_quiz():
    for key in ["quiz_questions", "current", "score", "answered", "selected"]:
        st.session_state.pop(key, None)
    st.session_state.started = False

if "started" not in st.session_state:
    st.session_state.started = False

if not st.session_state.started:
    categories = ["All Categories"] + sorted({q["category"] for q in QUESTIONS})
    category = st.selectbox("Choose category", categories)
    difficulty = st.selectbox("Choose difficulty", ["All Levels", "Easy", "Medium", "Hard"])

    if st.button("Start Quiz", type="primary", use_container_width=True):
        selected_questions = [
            q for q in QUESTIONS
            if (category == "All Categories" or q["category"] == category)
            and (difficulty == "All Levels" or q["difficulty"] == difficulty)
        ]
        if not selected_questions:
            st.warning("No questions match your selection.")
        else:
            random.shuffle(selected_questions)
            st.session_state.quiz_questions = selected_questions
            st.session_state.current = 0
            st.session_state.score = 0
            st.session_state.answered = False
            st.session_state.selected = None
            st.session_state.started = True
            st.rerun()

    st.info("24 questions • General Knowledge • Science • Sports • Movies")

elif st.session_state.current < len(st.session_state.quiz_questions):
    questions = st.session_state.quiz_questions
    q = questions[st.session_state.current]
    total = len(questions)

    st.progress((st.session_state.current + 1) / total)
    left, right = st.columns(2)
    left.caption(f"Question {st.session_state.current + 1} of {total}")
    right.caption(f"Score: {st.session_state.score}")

    st.markdown(f"**{q['category']} • {q['difficulty']}**")
    st.subheader(q["question"])

    option_labels = [f"{chr(65+i)}. {option}" for i, option in enumerate(q["options"])]
    selected_label = st.radio(
        "Choose your answer",
        option_labels,
        index=None,
        key=f"answer_{st.session_state.current}",
        disabled=st.session_state.answered
    )
    selected_index = option_labels.index(selected_label) + 1 if selected_label else None

    if not st.session_state.answered:
        if st.button("Submit Answer", type="primary", use_container_width=True,
                     disabled=(selected_index is None)):
            st.session_state.selected = selected_index
            st.session_state.answered = True
            if selected_index == q["answer"]:
                st.session_state.score += 1
            st.rerun()
    else:
        if st.session_state.selected == q["answer"]:
            st.success("Correct! ✓")
        else:
            correct_option = q["options"][q["answer"] - 1]
            st.error(f"Incorrect. The correct answer is: {correct_option}")
        st.info(q["explanation"])

        button_text = "See Results" if st.session_state.current == total - 1 else "Next Question →"
        if st.button(button_text, type="primary", use_container_width=True):
            st.session_state.current += 1
            st.session_state.answered = False
            st.session_state.selected = None
            st.rerun()

else:
    total = len(st.session_state.quiz_questions)
    score = st.session_state.score
    percentage = round((score / total) * 100)

    st.balloons()
    st.subheader("🎉 Quiz Completed!")
    st.metric("Your Score", f"{score} / {total}")
    st.metric("Percentage", f"{percentage}%")

    if percentage >= 80:
        st.success("Excellent work!")
    elif percentage >= 50:
        st.info("Good effort! Keep practising.")
    else:
        st.warning("Keep learning. You can do better!")

    if st.button("Play Again", type="primary", use_container_width=True):
        reset_quiz()
        st.rerun()
