import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from analyzer import load_file
from ai_agent import create_agent

st.title("AI Spreadsheet Analyzer")

# Upload file
uploaded_file = st.file_uploader("Upload Excel or CSV File")

if uploaded_file:

    # Load file
    df = load_file(uploaded_file)

    # Data preview
    st.subheader("Data Preview")
    st.dataframe(df.head())

    # Data summary
    st.subheader("Data Summary")
    st.write(df.describe())

    # Column selection
    column = st.selectbox("Choose column", df.columns)

    # Column statistics
    st.write("Selected column:", column)
    st.write("Average:", df[column].mean())
    st.write("Maximum:", df[column].max())
    st.write("Minimum:", df[column].min())

    # Chart
    st.subheader("Column Chart")

    fig, ax = plt.subplots()
    ax.hist(df[column])
    st.pyplot(fig)

    # Simple bar chart
    st.subheader("Bar Chart")
    st.bar_chart(df[column])

    # Create AI agent
    agent = create_agent(df)

    # Ask AI question
    question = st.text_input("Ask a question about your data")

    if question:
        response = agent.run(question)
        st.write(response)