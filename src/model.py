import pandas as pd
import pickle

from nltk.stem.porter import PorterStemmer
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity


# Load dataset
movies = pd.read_csv("data/final_movies.csv")


# Create stemmer
ps = PorterStemmer()


# Stemming function
def stem(text):
    words = []

    for word in text.split():
        words.append(ps.stem(word))

    return " ".join(words)


# Apply stemming
movies["tags"] = movies["tags"].apply(stem)


# Vectorization
cv = CountVectorizer(
    max_features=5000,
    stop_words="english"
)

vectors = cv.fit_transform(movies["tags"]).toarray()

print("Vector Shape:", vectors.shape)


# Similarity matrix
similarity = cosine_similarity(vectors)

print("Similarity Matrix Shape:", similarity.shape)


# Save model
pickle.dump(
    movies,
    open("models/movie_list.pkl", "wb")
)

pickle.dump(
    similarity,
    open("models/similarity.pkl", "wb")
)

print("Model saved successfully!")