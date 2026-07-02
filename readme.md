# 🎬 Movie Recommendation System

![Python](https://img.shields.io/badge/Python-3.13-blue?logo=python)
![Streamlit](https://img.shields.io/badge/Streamlit-App-red?logo=streamlit)
![Scikit--Learn](https://img.shields.io/badge/Scikit--Learn-ML-orange?logo=scikitlearn)
![Internship](https://img.shields.io/badge/Internship-Codec%20Technologies-blueviolet)
![License](https://img.shields.io/badge/License-MIT-green)

## A Machine Learning project developed during my **Artificial Intelligence Internship at Codec Technologies** using **Content-Based Filtering** and **Cosine Similarity** to recommend similar movies.

---

## 📌 Internship Information

**Organization:** Codec Technologies

**Internship Role:** Artificial Intelligence Intern

**Internship Duration:** June 01, 2026 – June 30, 2026

**Project:** Movie Recommendation System

This project was completed as part of my Artificial Intelligence Internship, where I gained practical experience in machine learning, data preprocessing, feature engineering, and recommendation systems. :contentReference[oaicite:1]{index=1}

---

# 📖 Project Overview

Recommendation systems have become an essential component of modern streaming platforms and online entertainment services. This project implements a **Content-Based Movie Recommendation System** that suggests movies based on similarities between movie features.

The recommendation engine analyzes various attributes such as genres, keywords, cast members, directors, and movie descriptions to identify similar movies. Using Natural Language Processing (NLP) techniques and Cosine Similarity, the application generates meaningful movie recommendations.

---

# 🎯 Objectives

- Build a movie recommendation system using Machine Learning.
- Implement Content-Based Filtering.
- Perform data preprocessing and feature engineering.
- Generate movie recommendations based on movie similarity.
- Develop an interactive web application using Streamlit.

---

# ✨ Features

- Search and select a movie from the dataset.
- Recommend Top 10 similar movies.
- Content-Based Filtering algorithm.
- Fast recommendation generation using Cosine Similarity.
- Interactive Streamlit web interface.
- Simple and user-friendly design.

---

# 🛠️ Technologies Used

## Programming Language

- Python

## Libraries

- Pandas
- NumPy
- Scikit-learn
- NLTK
- Pickle

## Framework

- Streamlit

## Machine Learning Concepts

- Content-Based Filtering
- Feature Engineering
- Count Vectorizer
- Cosine Similarity
- Natural Language Processing (NLP)

---

# 📂 Dataset

The project uses the **TMDB 5000 Movie Dataset**, which contains movie metadata such as:

- Movie Title
- Genres
- Overview
- Keywords
- Cast
- Crew
- Movie ID

---

# 🧠 Machine Learning Workflow

```text
TMDB Movie Dataset
        │
        ▼
Data Preprocessing
        │
        ▼
Feature Engineering
        │
        ▼
Text Vectorization
 (CountVectorizer)
        │
        ▼
Cosine Similarity Matrix
        │
        ▼
Recommendation Engine
        │
        ▼
Streamlit Web Application
```

---

# ⚙️ Project Structure

```text
movie-recommendation-system/
│
├── data/
│   ├── tmdb_5000_movies.csv
│   ├── tmdb_5000_credits.csv
│   ├── clean_movies.csv
│   └── final_movies.csv
│
├── models/
│   ├── movie_list.pkl
│   └── similarity.pkl
│
├── src/
│   ├── preprocessing.py
│   ├── feature_engineering.py
│   ├── model.py
│   └── recommender.py
│
├── app.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

# 🔄 Project Workflow

```mermaid
graph TD

A[TMDB Dataset]
-->B[Data Preprocessing]

B-->C[Feature Engineering]

C-->D[CountVectorizer]

D-->E[Cosine Similarity]

E-->F[Recommendation Engine]

F-->G[Streamlit Web Application]
```

---

# 🚀 Installation

## Clone the Repository

```bash
git clone https://github.com/charanepuri/movie-recommendation-system.git
```

---

## Navigate to Project

```bash
cd movie-recommendation-system
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Generate the Model Files

```bash
python src/preprocessing.py

python src/feature_engineering.py

python src/model.py
```

---

## Run the Application

```bash
streamlit run app.py
```

---

## 📸 Application Preview

### Home Screen

![Home Screen](screenshots/home.png)

### Movie Recommendations

![Recommendations](screenshots/recommendations.png)

---

# 📈 Learning Outcomes

Through this project, I learned:

- Data Cleaning and Preprocessing
- Feature Engineering
- Recommendation Systems
- Natural Language Processing
- Count Vectorizer
- Cosine Similarity
- Machine Learning Workflow
- Model Serialization using Pickle
- Streamlit Application Development

---

# 💼 Skills Demonstrated

- Python
- Machine Learning
- Recommendation Systems
- Content-Based Filtering
- Natural Language Processing
- Data Preprocessing
- Feature Engineering
- Scikit-learn
- Pandas
- NumPy
- Streamlit

---

# 🤝 Acknowledgements

- Codec Technologies for providing the internship opportunity and project experience. :contentReference[oaicite:2]{index=2}
- TMDB for providing the movie metadata dataset.
- Scikit-learn Documentation.
- Streamlit Documentation.

---

# 👨‍💻 Author

**Charan Teja Epuri**

- GitHub: [Profile](https://github.com/charanepuri)

- Portfolio(Django): [Link](https://portfolio-site-django.onrender.com)

- LinkedIn: [Profile](https://www.linkedin.com/in/charan-teja-972aa9231)

- Portfolio(React): [Link](https://charan-react-portfolio.vercel.app)

---

## ⭐ If you found this project helpful, consider giving it a Star!
