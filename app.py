import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

from database import cursor, conn
from voice import speak
from ai import ask_ai

st.set_page_config(page_title="Memora", layout="wide")

st.title("🧠 Memora – AI Memory & Wellness Companion")

menu = st.sidebar.selectbox(
    "Navigation",
    [
        "AI Chat",
        "Memory Diary",
        "Mood Tracker",
        "Reminders",
        "Caregiver Dashboard",
        "SOS"
    ]
)

# ---------------- AI CHAT ----------------

if menu == "AI Chat":

    st.header("AI Companion")

    prompt = st.text_input("Talk with Memora")

    if st.button("Send"):

        reply = ask_ai(prompt)

        st.write("Memora:", reply)

# ---------------- MEMORY DIARY ----------------

elif menu == "Memory Diary":

    st.header("Memory Diary")

    memory = st.text_area("Write today's memory")

    if st.button("Save Memory"):

        cursor.execute(
            "INSERT INTO memories(memory) VALUES(?)",
            (memory,)
        )

        conn.commit()

        st.success("Memory saved")

# ---------------- MOOD TRACKER ----------------

elif menu == "Mood Tracker":

    st.header("Mood Tracker")

    mood = st.selectbox(
        "How do you feel today?",
        ["Happy","Sad","Neutral","Anxious","Excited"]
    )

    if st.button("Save Mood"):

        cursor.execute(
            "INSERT INTO moods(mood) VALUES(?)",
            (mood,)
        )

        conn.commit()

        st.success("Mood recorded")

# ---------------- REMINDERS ----------------

elif menu == "Reminders":

    st.header("Daily Reminders")

    reminder = st.text_input("Enter reminder")

    if st.button("Add Reminder"):

        cursor.execute(
            "INSERT INTO reminders(text) VALUES(?)",
            (reminder,)
        )

        conn.commit()

        speak("Reminder saved")

        st.success("Reminder added")

# ---------------- DASHBOARD ----------------

elif menu == "Caregiver Dashboard":

    st.header("Caregiver Dashboard")

    data = cursor.execute("SELECT mood FROM moods").fetchall()

    if data:

        df = pd.DataFrame(data, columns=["Mood"])

        counts = df["Mood"].value_counts()

        fig, ax = plt.subplots()

        counts.plot(kind="bar", ax=ax)

        st.pyplot(fig)

    else:

        st.info("No mood data available")

# ---------------- SOS ----------------

elif menu == "SOS":

    st.header("Emergency Support")

    st.warning("Press in case of emergency")

    if st.button("Send Alert"):

        speak("Emergency alert sent")

        st.error("Caregiver notified")