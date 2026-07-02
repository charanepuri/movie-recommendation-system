import pandas as pd


def load_data():
    movies = pd.read_csv("data/tmdb_5000_movies.csv")
    credits = pd.read_csv("data/tmdb_5000_credits.csv")

    movies = movies.merge(credits, on="title")

    movies = movies[
    [
        "movie_id",
        "title",
        "overview",
        "genres",
        "keywords",
        "cast",
        "crew"
            ]
        ]
    
    return movies


if __name__ == "__main__":
    movies = load_data()

    print(movies.shape)
    print(movies.columns)
    
    # print(movies.isnull().sum())
    movies.dropna(inplace=True)
    print(movies.isnull().sum())
    
    movies.drop_duplicates(inplace=True)
    print("Remaining Movies:", movies.shape[0])
    
    print(movies.head())
    
    movies.to_csv("data/clean_movies.csv", index=False)

print("Clean dataset saved successfully!")