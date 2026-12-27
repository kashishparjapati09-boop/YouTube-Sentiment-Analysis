# YouTube Comment Sentiment Analysis

## Overview
A Python and Streamlit application that analyzes
YouTube video comments and classifies them into
Positive, Negative and Neutral sentiments.

## Features
- User login and signup
- YouTube comment extraction
- Text preprocessing
- Sentiment analysis
- Interactive pie chart
- Analysis history
- CSV export

## Technologies
- Python
- Streamlit
- NLTK
- TextBlob
- Pandas
- Matplotlib
- YouTube Data API v3
- SQLite

## Installation

Install dependencies:

pip install -r requirements.txt

Set the YouTube API key in your environment:

YOUTUBE_API_KEY=your_api_key

Run:

streamlit run frontend.py

## Project Structure

- auth.py – Authentication
- backend.py – YouTube API and sentiment analysis
- db.py – Database operations
- frontend.py – Streamlit interface
- style.css – Custom styling

## Author
Kashish
MCA Student | AI & Machine Learning