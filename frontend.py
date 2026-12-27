import streamlit as st
from auth import signup, login
from db import create_table, create_history_table, save_history
from backend import get_youtube_comments, analyze_sentiment, visualize_sentiments

import re
import pandas as pd
from collections import Counter
import sqlite3

# ---------------- INIT ----------------
create_table()
create_history_table()

st.set_page_config(page_title="YouTube Sentiment Analysis", layout="wide")

# ---------------- CSS ----------------
with open("style.css") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

# ---------------- SESSION ----------------
if "logged_in" not in st.session_state:
    st.session_state["logged_in"] = False

# ---------------- LOGIN / SIGNUP ----------------
if not st.session_state["logged_in"]:

    st.title("🔐 YouTube Sentiment Analyzer")

    menu = ["Login", "Signup"]
    choice = st.radio("", menu, horizontal=True)

    if choice == "Login":
        email = st.text_input("Email")
        password = st.text_input("Password", type="password")

        if st.button("Login"):
            user = login(email, password)
            if user:
                st.session_state["logged_in"] = True
                st.session_state["user_email"] = email
                st.success("Login Successful 🎉")
                st.rerun()
            else:
                st.error("Invalid credentials")

    elif choice == "Signup":
        name = st.text_input("Full Name")
        email = st.text_input("Email")
        password = st.text_input("Password", type="password")

        if st.button("Create Account"):
            if signup(name, email, password):
                st.success("Account Created ✅")
            else:
                st.error("User already exists")

# ---------------- MAIN APP ----------------
else:

    st.sidebar.success(f"👤 {st.session_state['user_email']}")

    if st.sidebar.button("Logout"):
        st.session_state.clear()
        st.rerun()

    # Extract video ID
    def extract_video_id(url):
        match = re.search(r"(?:v=|\/)([0-9A-Za-z_-]{11}).*", url)
        return match.group(1) if match else None

    # Sidebar Navigation
    st.sidebar.title("📂 Navigation")
    page = st.sidebar.radio("Go to", ["🏠 Home", "📊 Analyze", "📜 History", "ℹ️ About"])

    # ---------------- HOME ----------------
    if page == "🏠 Home":
        st.title("🎬 YouTube Comment Sentiment Analysis")
        st.write("""
    Welcome to the *YouTube Sentiment Analyzer*!

    🎯 Features:
    - Analyze sentiments (Positive, Negative, Neutral) from YouTube video comments
    - Uses Google API + TextBlob
    - Interactive Pie Chart visualization
    - CSV download of results

    
    """)

    # ---------------- ANALYZE ----------------
    elif page == "📊 Analyze":
        st.title("🔍 Analyze YouTube Comments")

        video_url = st.text_input("Paste YouTube Video Link:")

        if st.button("Analyze Comments"):
            if video_url:
                video_id = extract_video_id(video_url)

                if video_id:
                    with st.spinner("Analyzing..."):
                        comments = get_youtube_comments(video_id)

                        if not comments:
                            st.warning("No comments found")
                        else:
                            df = analyze_sentiment(comments)

                            st.success("Analysis Complete ✅")
                            st.dataframe(df)

                            sentiment_counts = Counter(df["Sentiment"])

                            # SAVE HISTORY
                            save_history(
                                st.session_state["user_email"],
                                video_url,
                                sentiment_counts.get("Positive", 0),
                                sentiment_counts.get("Negative", 0),
                                sentiment_counts.get("Neutral", 0)
                            )

                            visualize_sentiments(sentiment_counts)

                            st.download_button(
                                "Download CSV",
                                df.to_csv(index=False),
                                file_name="sentiment.csv"
                            )
                else:
                    st.error("Invalid URL")
            else:
                st.warning("Enter video link")

    # ---------------- HISTORY ----------------
    elif page == "📜 History":
        st.title("📜 Your Analysis History")

        conn = sqlite3.connect("users.db")

        query = f"""
        SELECT video_url, positive, negative, neutral, created_at
        FROM history
        WHERE user_email='{st.session_state["user_email"]}'
        ORDER BY created_at DESC
        """

        history_df = pd.read_sql_query(query, conn)

        if len(history_df) == 0:
            st.info("No history found")
        else:
            st.dataframe(history_df, use_container_width=True)

    # ---------------- ABOUT ----------------
    elif page == "ℹ️ About":
        st.title("ℹ️ About")
        st.write("""
    *📌 Project Title:* YouTube Comment Sentiment Analysis  
    *🛠️ Built With:* Python, Streamlit, TextBlob, Google API  
    *🎨 Frontend:* Streamlit UI (Dark mode compatible)  
    *💡 Description:*  
    This app uses the YouTube Data API to fetch comments and then classifies them into:
    - ✅ Positive
    - ❌ Negative
    - 😐 Neutral

    *📁 Developed by:* GAURAV SINGH BISHT using Visual Studio Code  
    """)