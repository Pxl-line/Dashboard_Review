import streamlit as st
import pandas as pd

st.title("Customer Review Insights")
df = pd.read_csv("classified_reviews.csv")

c1, c2 = st.columns(2)
c1.metric("Reviews analysed", len(df))
c2.metric("% negative", f"{(df.sentiment == 'negative').mean() * 100:.0f}%")

st.subheader("Sentiment split")
st.bar_chart(df.sentiment.value_counts())

st.subheader("What are unhappy users complaining about?")
st.bar_chart(df[df.sentiment == 'negative'].theme.value_counts())

theme = st.selectbox("Read reviews for a theme", df.theme.dropna().unique())
st.dataframe(df[df.theme == theme][['score', 'content', 'summary']].head(20))
