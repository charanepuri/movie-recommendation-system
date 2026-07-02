import pickle


movies = pickle.load(open("models/movie_list.pkl", "rb"))
similarity = pickle.load(open("models/similarity.pkl", "rb"))


def recommend(movie):
    if movie not in movies["title"].values:
        return []

    movie_index = movies[movies["title"] == movie].index[0]

    distances = similarity[movie_index]

    movie_list = sorted(
        enumerate(distances),
        reverse=True,
        key=lambda x: x[1]
    )

    recommendations = []

    for i in movie_list[1:11]:
        recommendations.append(
            movies.iloc[i[0]].title
        )

    return recommendations


if __name__ == "__main__":

    movie = input("Enter movie name: ")

    recommended_movies = recommend(movie)

    if recommended_movies:
        print("\nRecommended Movies:\n")
        for idx, title in enumerate(recommended_movies, start=1):
            print(f"{idx}. {title}")
    else:
        print("\nMovie not found in the dataset.")