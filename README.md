# Fake-Review-Detector

An AI-powered Fake Review Detection system built using Machine Learning, Natural Language Processing (NLP), and Streamlit.

The application analyzes product reviews and predicts whether a review is **Genuine** or **Fake**, helping users make more informed purchasing decisions.

## Live Demo

🌐 Streamlit App: https://fake-review-detector-160704.streamlit.app/


## Problem Statement

Online reviews strongly influence customer purchasing decisions. However, many e-commerce platforms contain fraudulent or misleading reviews that manipulate product ratings and customer trust.

This project aims to automatically identify suspicious reviews using Machine Learning and NLP techniques.


## Features

* Detects Fake and Genuine Reviews
* Text Preprocessing Pipeline
* TF-IDF Feature Extraction
* Machine Learning Classification
* Interactive Streamlit Web Application
* User-Friendly Interface
* Real-Time Predictions


## Technologies Used

### Programming Language

* Python

### Libraries

* Streamlit
* Pandas
* NumPy
* Scikit-Learn
* NLTK
* Joblib

### Machine Learning

* TF-IDF Vectorization
* Text Classification Models

### Deployment

* Streamlit Community Cloud


## Project Structure

```bash
Fake-Review-Detector/
│
├── app.py
├── train_model.py
├── preprocess.py
├── combine_data.py
├── convert_json.py
├── scraper.py
│
├── model/
│   ├── fake_review_model.pkl
│   ├── tfidf_vectorizer.pkl
│   └── vectorizer.pkl
│
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/PragatiMaurya16/Fake-Review-Detector.git
cd Fake-Review-Detector
```

### 2. Create Virtual Environment

```bash
python -m venv venv
```

Activate environment:

#### Windows

```bash
venv\Scripts\activate
```

#### Linux / Mac

```bash
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Run the Application

```bash
streamlit run app.py
```

The application will start locally and open in your browser.


## How It Works

1. User enters a product review.
2. Text preprocessing removes noise and cleans the review.
3. TF-IDF converts text into numerical features.
4. The trained machine learning model analyzes the review.
5. The system predicts whether the review is Fake or Genuine.


## Machine Learning Pipeline

Review Text
↓
Text Cleaning
↓
Tokenization
↓
TF-IDF Vectorization
↓
Trained ML Model
↓
Prediction Output


## Use Cases

* E-commerce Platforms
* Product Review Verification
* Consumer Trust Enhancement
* Review Quality Monitoring
* Research in NLP and Text Classification


## Future Improvements

* Deep Learning Models (LSTM / BERT)
* Review Sentiment Analysis
* Review Authenticity Score
* User Behavioral Analysis
* Explainable AI Predictions
* Browser Extension Integration


## Author

Pragati Maurya

B.Tech Student | Machine Learning & Data Science Enthusiast

GitHub:
https://github.com/PragatiMaurya16


## Support

If you found this project useful, consider giving it a star on GitHub.

It helps others discover the project and supports future development.
