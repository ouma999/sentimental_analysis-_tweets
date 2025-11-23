import streamlit as st
import joblib
import pandas as pd
import re
from wordcloud import WordCloud
import matplotlib.pyplot as plt
from collections import Counter

# Load model and vectorizer
model = joblib.load("sentiment_model.pkl")
vectorizer = joblib.load("tfidf_vectorizer.pkl")

# Preprocess text
def clean_text(text):
    text = str(text).lower()
    text = re.sub(r"http\S+|www\S+", "", text)
    text = re.sub(r"@[A-Za-z0-9_]+", "", text)
    text = re.sub(r"#", "", text)
    text = re.sub(r"[^\w\s]", "", text)
    return text

st.set_page_config(page_title="Airline Tweet Sentiment Demo", layout="wide")
st.title("American Airlines Tweet Sentiment Analysis")

option = st.radio("Choose Mode:", ["Single Tweet Prediction", "Airline Insights"])

if option == "Single Tweet Prediction":
    tweet = st.text_area("Enter a tweet:")
    if tweet:
        processed = clean_text(tweet)
        X = vectorizer.transform([processed])
        sentiment = model.predict(X)[0]
        st.markdown(f"**Predicted Sentiment:** {sentiment.capitalize()}")

elif option == "Airline Insights":
    df = pd.read_csv("Tweets.csv")
    airlines = df['airline'].unique()
    airline_choice = st.selectbox("Select an Airline:", airlines)
    df_airline = df[df['airline'] == airline_choice]
    
    st.subheader(f"Sentiment Distribution for {airline_choice}")
    st.bar_chart(df_airline['airline_sentiment'].value_counts())
    
    for sentiment_type in ["positive","negative","neutral"]:
        text = " ".join(df_airline[df_airline['airline_sentiment']==sentiment_type]['text'])
        if text.strip():
            st.subheader(f"{sentiment_type.capitalize()} Word Cloud")
            wordcloud = WordCloud(width=800, height=400, background_color='white').generate(text)
            plt.figure(figsize=(12,6))
            plt.imshow(wordcloud, interpolation='bilinear')
            plt.axis('off')
            st.pyplot(plt)
    
    st.subheader("Top Keywords by Sentiment")
    for sentiment_type in ["positive","negative","neutral"]:
        text = " ".join(df_airline[df_airline['airline_sentiment']==sentiment_type]['text'])
        if text.strip():
            words = [w for w in clean_text(text).split() if len(w) > 2]
            top_words = Counter(words).most_common(10)
            st.markdown(f"**{sentiment_type.capitalize()} tweets:** {', '.join([w for w,_ in top_words])}")
