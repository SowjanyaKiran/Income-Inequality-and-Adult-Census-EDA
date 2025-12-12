import streamlit as st
import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt
import os

# Configure Streamlit page
st.set_page_config(page_title="Census EDA App", layout="wide")

# Create artifacts folder
os.makedirs("artifacts", exist_ok=True)

st.title("📊 Income-Inequality and Adult Census Dataset EDA App")

# File uploader
uploaded_file = st.file_uploader("Upload CSV file", type=["csv"])

if uploaded_file:
    # Load dataset
    df = pd.read_csv(uploaded_file)
    st.success("File uploaded successfully!")

    # Show raw data
    st.subheader("Preview of Dataset")
    st.dataframe(df.head())

    # Show shape
    st.write("Shape:", df.shape)

    # Show column types
    st.subheader("Column Types")
    st.write(df.dtypes)

    # Numeric columns
    num_cols = df.select_dtypes(include=[np.number]).columns.tolist()

    # Categorical columns
    cat_cols = df.select_dtypes(include=["object"]).columns.tolist()

    st.write("Numeric Columns:", num_cols)
    st.write("Categorical Columns:", cat_cols)


    # =============================
    # UNIVARIATE NUMERIC PLOTS
    # =============================
    st.subheader("📈 Numeric Column Distributions")

    for col in num_cols:
        st.write(f"### {col} Distribution")

        fig, ax = plt.subplots(figsize=(6, 4))
        sns.histplot(df[col].dropna(), bins=30, kde=False, ax=ax)
        plt.xticks(rotation=45)
        st.pyplot(fig)

        fig.savefig(f"artifacts/{col}_distribution.png", dpi=150, bbox_inches='tight')


    # =============================
    # CATEGORICAL COLUMN PLOTS
    # =============================
    st.subheader("📊 Categorical Column Counts")

    for col in cat_cols:
        st.write(f"### {col} Counts")

        fig, ax = plt.subplots(figsize=(6, 4))
        counts = df[col].value_counts()

        sns.barplot(x=counts.index, y=counts.values, ax=ax)
        plt.xticks(rotation=45)
        plt.ylabel("Count")

        st.pyplot(fig)

        fig.savefig(f"artifacts/{col}_counts.png", dpi=150, bbox_inches='tight')


    # =============================
    # CORRELATION HEATMAP
    # =============================
    st.subheader("🔥 Correlation Heatmap")

    if len(num_cols) >= 2:
        corr = df[num_cols].corr()

        fig, ax = plt.subplots(figsize=(8, 6))
        sns.heatmap(corr, annot=True, fmt=".2f", cmap="vlag", center=0, ax=ax)
        st.pyplot(fig)

        fig.savefig("artifacts/numeric_correlation.png", dpi=150, bbox_inches='tight')

    else:
        st.warning("Not enough numeric columns to compute correlation heatmap.")

else:
    st.info("Please upload a CSV file to begin.")


st.markdown("---")
st.write("Built with ❤️ using Streamlit")
