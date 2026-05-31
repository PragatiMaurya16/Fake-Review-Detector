import pandas as pd
import re
import nltk
from nltk.corpus import stopwords

nltk.download('stopwords')

# load dataset
df = pd.read_csv("data/final_reviews_dataset.csv")

# stopwords
stop_words = set(stopwords.words('english'))

# cleaning function
def clean_text(text):

    text = str(text).lower()

    # remove urls
    text = re.sub(r"http\S+", "", text)

    # remove special characters
    text = re.sub(r"[^a-zA-Z\s]", "", text)

    # tokenize
    words = text.split()

    # remove stopwords
    words = [
        word for word in words
        if word not in stop_words
    ]

    return " ".join(words)

# clean reviews
df['clean_review'] = df['review'].apply(clean_text)

# remove empty rows
df = df[df['clean_review'].str.strip() != ""]

# save cleaned file
df.to_csv("data/cleaned_reviews.csv", index=False)

print(df.head())

print("Preprocessing completed!")