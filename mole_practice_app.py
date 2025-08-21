import streamlit as st
import random
import pandas as pd
import os

# ------------------------------
# COMPLETE QUESTION BANK (5 per sub-topic)
# ------------------------------
question_bank = [
    # 1. Mole & Avogadro (Structure 1.4.1)
    {"topic": "Mole & Avogadro", "difficulty": "Easy", "question": "How many molecules are in 2.0 mol of H₂O?", "answer": "1.204 × 10^24 molecules"},
    {"topic": "Mole & Avogadro", "difficulty": "Medium", "question": "How many atoms are present in 0.50 mol of CO₂?", "answer": "9.033 × 10^23 atoms"},
    {"topic": "Mole & Avogadro", "difficulty": "Medium", "question": "A sample contains 3.011×10^24 particles. How many moles are present?", "answer": "5.0 mol"},
    {"topic": "Mole & Avogadro", "difficulty": "Hard", "question": "How many electrons are there in 1 mol of Na?", "answer": "6.022 × 10^23 electrons"},
    {"topic": "Mole & Avogadro", "difficulty": "Hard", "question": "Calculate the number of formula units in 0.75 mol of NaCl.", "answer": "4.517 × 10^23 formula units"},
    
    # 2. Relative Masses (Structure 1.4.2)
    {"topic": "Relative Masses", "difficulty": "Easy", "question": "Calculate Mr of H₂SO₄ (H=1.01, S=32.07, O=16.00).", "answer": "98.09 g/mol"},
    {"topic": "Relative Masses", "difficulty": "Medium", "question": "Find Mr of Na₂CO₃ (Na=22.99, C=12.01, O=16.00).", "answer": "105.99 g/mol"},
    {"topic": "Relative Masses", "difficulty": "Medium", "question": "Determine relative molecular mass of CH₃COOH.", "answer": "60.05 g/mol"},
    {"topic": "Relative Masses", "difficulty": "Hard", "question": "A compound has formula C₆H₁₂O₆. Find total number of atoms in 0.25 mol.", "answer": "4.516 × 10^24 atoms"},
    {"topic": "Relative Masses", "difficulty": "Hard", "question": "Calculate Mr of Fe₂O₃ (Fe=55.85, O=16.00).", "answer": "159.7 g/mol"},
    
    # 3. Empirical & Molecular Formula (Structure 1.4.4)
    {"topic": "Empirical/Molecular Formula", "difficulty": "Easy", "question": "A compound contains 40% C, 6.7% H, 53.3% O. Determine empirical formula.", "answer": "CH2O"},
    {"topic": "Empirical/Molecular Formula", "difficulty": "Medium", "question": "Empirical formula = CH2O, Mr = 180. Determine molecular formula.", "answer": "C6H12O6"},
    {"topic": "Empirical/Molecular Formula", "difficulty": "Medium", "question": "Combustion of 0.50 g compound produces 0.88 g CO2 and 0.36 g H2O. Find empirical formula.", "answer": "C6H10O"},
    {"topic": "Empirical/Molecular Formula", "difficulty": "Hard", "question": "Compound has 52.2% C, 34.8% O, 13.0% H. Find empirical formula.", "answer": "C4H5O3"},
    {"topic": "Empirical/Molecular Formula", "difficulty": "Hard", "question": "Molecular formula of benzene is C6H6. What is the empirical formula?", "answer": "CH"},
    
    # 4. Molar Concentration (Structure 1.4.5)
    {"topic": "Concentration", "difficulty": "Easy", "question": "Calculate molarity of 0.5 mol NaOH in 250 cm³ solution.", "answer": "2.0 mol dm^-3"},
    {"topic": "Concentration", "difficulty": "Medium", "question": "How many grams of NaCl needed for 500 cm³ of 0.2 mol dm^-3 solution (Mr=58.44)?", "answer": "5.844 g"},
    {"topic": "Concentration", "difficulty": "Medium", "question": "10 cm³ of 0.15 mol dm^-3 solution is diluted to 100 cm³. Find new concentration.", "answer": "0.015 mol dm^-3"},
    {"topic": "Concentration", "difficulty": "Hard", "question": "A solution contains 0.3 g of KCl in 100 cm³. Find molarity.", "answer": "0.04 mol dm^-3"},
    {"topic": "Concentration", "difficulty": "Hard", "question": "Convert 2.0 mol dm^-3 NaOH solution to g dm^-3 (Mr=40).", "answer": "80 g dm^-3"},
    
    # 5. Gases & Ideal Gas (Structure 1.4.6 & 1.5)
    {"topic": "Gases & Ideal Gas", "difficulty": "Easy", "question": "Calculate volume of 1 mol ideal gas at STP (Vm = 22.7 dm³).", "answer": "22.7 dm³"},
    {"topic": "Gases & Ideal Gas", "difficulty": "Medium", "question": "2 mol O₂ occupy 10 dm³ at 300 K. Find pressure using PV=nRT (R=8.31).", "answer": "0.50 MPa"},
    {"topic": "Gases & Ideal Gas", "difficulty": "Medium", "question": "Calculate number of moles in 11.35 dm³ of gas at STP.", "answer": "0.50 mol"},
    {"topic": "Gases & Ideal Gas", "difficulty": "Hard", "question": "A balloon contains 0.50 mol He at 1.0 atm and 298 K. Calculate volume.", "answer": "12.2 dm³"},
    {"topic": "Gases & Ideal Gas", "difficulty": "Hard", "question": "Explain why real gases deviate from ideal behavior at low T and high P.", "answer": "Low T → particles slower → forces significant; High P → particles closer → finite volume matters"},
]

# ------------------------------
# FILE FOR TRACKING STUDENT PROGRESS
# ------------------------------
progress_file = "student_progress.csv"
if not os.path.exists(progress_file):
    df = pd.DataFrame(columns=["Question", "Topic", "Difficulty", "Student Response", "Correct Answer"])
    df.to_csv(progress_file, index=False)

# ------------------------------
# STREAMLIT APP
# ------------------------------
st.title("IB DP HL Chemistry: Mole & Gas Practice (5 Questions per Sub-topic)")

# Sidebar filters
topic_options = list(set([q["topic"] for q in question_bank]))
selected_topic = st.sidebar.selectbox("Select Topic", ["All"] + topic_options)
difficulty_options = ["All", "Easy", "Medium", "Hard"]
selected_difficulty = st.sidebar.selectbox("Select Difficulty", difficulty_options)

# Filter questions
filtered_questions = [q for q in question_bank if
                      (selected_topic == "All" or q["topic"] == selected_topic) and
                      (selected_difficulty == "All" or q["difficulty"] == selected_difficulty)]

if not filtered_questions:
    st.warning("No questions found for selected filters.")
else:
    # Initialize session state
    if "current_question" not in st.session_state:
        st.session_state.current_question = random.choice(filtered_questions)
        st.session_state.correct_count = 0
        st.session_state.total_attempts = 0

    def next_question():
        st.session_state.current_question = random.choice(filtered_questions)
        st.session_state.answer_submitted = False
        st.session_state.student_input = ""

    # Show question
    q = st.session_state.current_question
    st.subheader(f"Topic: {q['topic']} | Difficulty: {q['difficulty']}")
    st.write(q["question"])

    # Load progress
    df_progress = pd.read_csv(progress_file)

    # Text input for student answer
    if "answer_submitted" not in st.session_state:
        st.session_state.answer_submitted = False
    if "student_input" not in st.session_state:
        st.session_state.student_input = ""

    st.session_state.student_input = st.text_input("Type your answer here:", value=st.session_state.student_input)

    if st.button("Submit Answer") and not st.session_state.answer_submitted:
        st.session_state.total_attempts += 1
        if st.session_state.student_input.strip().lower() == q["answer"].strip().lower():
            st.session_state.correct_count += 1
            st.success("Correct!")
            student_response = "Correct"
        else:
            st.error(f"Incorrect! Correct answer: {q['answer']}")
            student_response = "Incorrect"

        # Save progress
        new_entry = pd.DataFrame([{
            "Question": q["question"],
            "Topic": q["topic"],
            "Difficulty": q["difficulty"],
            "Student Response": student_response,
            "Correct Answer": q["answer"]
        }])
        df_progress = pd.concat([df_progress, new_entry], ignore_index=True)
        df_progress.to_csv(progress_file, index=False)

        st.session_state.answer_submitted = True

    # Next Question button
    if st.button("Next Question"):
        next_question()

    # Progress display
    st.info(f"Progress this session: {st.session_state.correct_count}/{st.session_state.total_attempts} correct")

    # Show analytics
    if st.checkbox("Show Performance Analytics"):
        if df_progress.empty:
            st.warning("No progress recorded yet.")
        else:
            st.subheader("Overall Performance")
            total = len(df_progress)
            correct = len(df_progress[df_progress["Student Response"] == "Correct"])
            st.write(f"Total questions attempted: {total}")
            st.write(f"Total correct: {correct} ({correct/total*100:.1f}%)")

            st.subheader("Performance by Topic")
            topic_stats = df_progress.groupby("Topic")["Student Response"].apply(
                lambda x: (x=="Correct").sum()/len(x)*100
            ).reset_index().rename(columns={"Student Response":"% Correct"})
            st.bar_chart(topic_stats.set_index("Topic"))

            st.subheader("Performance by Difficulty")
            diff_stats = df_progress.groupby("Difficulty")["Student Response"].apply(
                lambda x: (x=="Correct").sum()/len(x)*100
            ).reset_index().rename(columns={"Student Response":"% Correct"})
            st.bar_chart(diff_stats.set_index("Difficulty"))

            st.subheader("View All Saved Progress")
            st.dataframe(df_progress)

# ------------------------------
# RESET PROGRESS BUTTON
# ------------------------------
if st.sidebar.button("Reset Progress"):
    if os.path.exists(progress_file):
        os.remove(progress_file)
    st.session_state.correct_count = 0
    st.session_state.total_attempts = 0
    st.session_state.current_question = None
    st.session_state.answer_submitted = False
    st.session_state.student_input = ""
    # Recreate empty progress CSV
    df_empty = pd.DataFrame(columns=["Question", "Topic", "Difficulty", "Student Response", "Correct Answer"])
    df_empty.to_csv(progress_file, index=False)
    st.success("Progress has been reset. You can start a new session now.")
