import sqlite3
from datetime import date
import streamlit as st

st.set_page_config(page_title="Mindspace Check-in", page_icon="🧠")
st.title("🧠 Mindspace Daily Check-in")
st.caption("Private. Use a nickname, not your real name.")

nickname = st.text_input("Nickname")
mood = st.slider("How is your mood today? (1 = low, 5 = great)", 1, 5, 3)
sleep = st.number_input("Hours slept", 0.0, 24.0, 7.0, step=0.5)
note = st.text_area("Anything you want to write? (optional)")

if st.button("Save check-in"):
    if not nickname.strip():
        st.warning("Please enter a nickname.")
    else:
        conn = sqlite3.connect("mindspace.db")
        conn.execute("""CREATE TABLE IF NOT EXISTS live_checkins (
            nickname TEXT, checkin_date TEXT, mood_score INTEGER,
            sleep_hours REAL, note TEXT)""")
        conn.execute("INSERT INTO live_checkins VALUES (?, ?, ?, ?, ?)",
                     (nickname.strip(), str(date.today()), mood, sleep, note))
        conn.commit()
        conn.close()
        st.success("Saved. Thank you for checking in 💙")

st.divider()
st.caption("If you feel unsafe, call 112 (emergency) right away.")