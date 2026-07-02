import pandas as pd
import ast


# ----------------------------------------
# Load Clean Dataset
# ----------------------------------------

movies = pd.read_csv("data/clean_movies.csv")


# ----------------------------------------
# Extract Genres / Keywords
# ----------------------------------------

def convert(text):
    result = []

    for item in ast.literal_eval(text):
        result.append(item["name"])

    return result


# ----------------------------------------
# Extract Top 3 Cast Members
# ----------------------------------------

def convert_cast(text):
    result = []

    counter = 0

    for item in ast.literal_eval(text):
        if counter != 3:
            result.append(item["name"])
            counter += 1
        else:
            break

    return result


# ----------------------------------------
# Extract Director
# ----------------------------------------

def fetch_director(text):
    result = []

    for item in ast.literal_eval(text):
        if item["job"] == "Director":
            result.append(item["name"])
            break

    return result


# ----------------------------------------
# Remove Spaces
# Example:
# "Sam Worthington" -> "SamWorthington"
# ----------------------------------------

def remove_space(items):
    return [item.replace(" ", "") for item in items]


# ----------------------------------------
# Apply Feature Extraction
# ----------------------------------------

movies["genres"] = movies["genres"].apply(convert)

movies["keywords"] = movies["keywords"].apply(convert)

movies["cast"] = movies["cast"].apply(convert_cast)

movies["crew"] = movies["crew"].apply(fetch_director)


# ----------------------------------------
# Process Overview
# ----------------------------------------

movies["overview"] = movies["overview"].apply(lambda x: x.split())


# ----------------------------------------
# Remove Spaces
# ----------------------------------------

movies["genres"] = movies["genres"].apply(remove_space)

movies["keywords"] = movies["keywords"].apply(remove_space)

movies["cast"] = movies["cast"].apply(remove_space)

movies["crew"] = movies["crew"].apply(remove_space)


# ----------------------------------------
# Create Tags Column
# ----------------------------------------

movies["tags"] = (
    movies["overview"]
    + movies["genres"]
    + movies["keywords"]
    + movies["cast"]
    + movies["crew"]
)


# ----------------------------------------
# Create Final DataFrame
# ----------------------------------------

new_df = movies[
    [
        "movie_id",
        "title",
        "tags",
    ]
].copy()


# ----------------------------------------
# Convert List to String
# ----------------------------------------

new_df["tags"] = new_df["tags"].apply(lambda x: " ".join(x))


# ----------------------------------------
# Convert to Lowercase
# ----------------------------------------

new_df["tags"] = new_df["tags"].apply(lambda x: x.lower())


# ----------------------------------------
# Save Final Dataset
# ----------------------------------------

new_df.to_csv("data/final_movies.csv", index=False)

print("✅ Feature engineering completed successfully!")

print("\nFinal Dataset Shape:", new_df.shape)

print("\nSample Data:\n")
print(new_df.head())