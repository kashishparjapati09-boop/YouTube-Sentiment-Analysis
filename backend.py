import re
import nltk
import pandas as pd
import matplotlib.pyplot as plt
from collections import Counter
from textblob import TextBlob
from googleapiclient.discovery import build
import streamlit as st
import os

# Download stopwords
nltk.download('stopwords')
from nltk.corpus import stopwords

# Set up YouTube API

api_key = os.getenv("YOUTUBE_API_KEY")

if not api_key:
    raise ValueError("YouTube API key is not configured")

youtube = build(
    'youtube',
    'v3',
    developerKey=api_key
)

# ✅ Fetch comments
def get_youtube_comments(video_id):
    comments = []
    request = youtube.commentThreads().list(
        part='snippet',
        videoId=video_id,
        maxResults=100,
    )
    response = request.execute()

    for item in response['items']:
        comments.append(item['snippet']['topLevelComment']['snippet']['textDisplay'])

    return comments

# ✅ Clean comment
def clean_comment(text):
    text = re.sub(r"http\S+", "", text)
    text = re.sub(r"[^a-zA-Z\s]", "", text)
    text = text.lower()
    text = " ".join([word for word in text.split() if word not in stopwords.words('english')])
    return text

# ✅ Sentiment analysis
def analyze_sentiment(comments):
    sentiment_results = []
    for comment in comments:
        cleaned = clean_comment(comment)
        blob = TextBlob(cleaned)
        polarity = blob.sentiment.polarity
        subjectivity = blob.sentiment.subjectivity
        sentiment = 'Positive' if polarity > 0 else 'Negative' if polarity < 0 else 'Neutral'
        sentiment_results.append({
            'Original Comment': comment,
            'Cleaned Comment': cleaned,
            'Polarity': polarity,
            'Subjectivity': subjectivity,
            'Sentiment': sentiment
        })
    return pd.DataFrame(sentiment_results)

# ✅ Pie chart visualization
def visualize_sentiments(sentiments):
    labels = list(sentiments.keys())
    values = list(sentiments.values())

    fig, ax = plt.subplots(figsize=(6, 6))
    ax.pie(values, labels=labels, autopct='%1.1f%%', colors=['red', 'blue', 'gray'], startangle=140)
    ax.set_title("YouTube Comment Sentiment Analysis (Pie Chart)")
    st.pyplot(fig)
