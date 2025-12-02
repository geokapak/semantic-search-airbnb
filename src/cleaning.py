import pandas as pd
import re

def clean_text(text):
    if pd.isna(text):
        return ""
    text = str(text)
    text = re.sub(r"<.*?>", " ", text)
    text = re.sub(r"\s+", " ", text)
    return text.strip()

def clean_dataframe(df):
    df["cleaned_text"] = df["comments"].apply(clean_text)
    df = df[df["cleaned_text"].str.len() > 0]
    return df
