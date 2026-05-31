import pandas as pd

# ---------------- AMAZON ----------------
amazon = pd.read_csv("data/amazon_clean.csv")

# if already cleaned
if 'review' in amazon.columns and 'label' in amazon.columns:
    amazon = amazon[['review', 'label']]

# if raw dataset
elif 'reviewText' in amazon.columns and 'class' in amazon.columns:
    amazon = amazon[['reviewText', 'class']]
    amazon.columns = ['review', 'label']

print("Amazon loaded!")

# ---------------- YELP ----------------
yelp = pd.read_csv("data/Yelp_review.csv", sep="\t")

yelp = yelp[['reviewContent', 'flagged']]
yelp.columns = ['review', 'label']

print("Yelp loaded!")

# ---------------- DECEPTIVE ----------------
deceptive = pd.read_csv("data/Deceptive_review.csv")

print(deceptive.columns)

# select correct columns
deceptive = deceptive[['text', 'deceptive']]
deceptive.columns = ['review', 'label']

# convert labels
deceptive['label'] = deceptive['label'].map({
    'truthful': 1,
    'deceptive': 0
})

print("Deceptive dataset loaded!")

# ---------------- COMBINE ----------------
df = pd.concat([amazon, yelp, deceptive], ignore_index=True)

# remove missing values
df.dropna(inplace=True)

# save final dataset
df.to_csv("data/final_reviews_dataset.csv", index=False)

print(df.head())

print(df['label'].value_counts())

print("Final dataset saved successfully!")