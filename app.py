import pickle
import streamlit as st

# ---------------------------------------
# Page Configuration
# ---------------------------------------

st.set_page_config(
    page_title="Movie Recommendation System",
    page_icon="🎬",
    layout="centered"
)

# ---------------------------------------
# Load Model
# ---------------------------------------

movies = pickle.load(open("models/movie_list.pkl", "rb"))
similarity = pickle.load(open("models/similarity.pkl", "rb"))

# ---------------------------------------
# Recommendation Function
# ---------------------------------------

def recommend(movie):
    if movie not in movies["title"].values:
        return []

    movie_index = movies[movies["title"] == movie].index[0]

    distances = similarity[movie_index]

    movie_list = sorted(
        list(enumerate(distances)),
        reverse=True,
        key=lambda x: x[1]
    )

    recommended_movies = []

    for i in movie_list[1:11]:
        recommended_movies.append(
            movies.iloc[i[0]].title
        )

    return recommended_movies


# ---------------------------------------
# UI
# ---------------------------------------

st.title("🎬 Movie Recommendation System")

st.write(
    """
    This application recommends movies similar to your selected movie
    using **Content-Based Filtering** and **Cosine Similarity**.
    """
)

selected_movie = st.selectbox(
    "Select a Movie",
    movies["title"].values
)

if st.button("Recommend"):

    recommendations = recommend(selected_movie)

    st.subheader("Recommended Movies")

    for movie in recommendations:
        st.write(f"🎥 {movie}")

st.markdown("---")

st.caption("Built using Python, Scikit-learn and Streamlit")