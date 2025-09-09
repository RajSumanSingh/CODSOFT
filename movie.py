import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Movie & Web Series dataset (Name + Genre)
data = {
    'Name': [
        'From',
        'Dark',
        'Interstellar',
        'Money Heist',
        'Stranger Things',
        'Breaking Bad',
        'Game of Thrones'
    ],
    'Genre': [
        'Science fiction, Horror, Mystery',
        'Thriller, Drama, Mystery, Science fiction, Suspense, Crime fiction, Detective fiction, Supernatural, Police procedural',
        'Sci-Fi Space Drama',
        'Crime, Thriller, Heist',
        'Sci-Fi Horror Mystery',
        'Drama, Crime, Mystery, Thriller',
        'History, Drama, Thriller, Adventure'
    ]
}

# Create DataFrame and add lowercase version of Name for case-insensitive matching
df = pd.DataFrame(data)
df['Name_lower'] = df['Name'].str.lower()

# Convert genres into numerical vectors using TF-IDF
vectorizer = TfidfVectorizer()
genre_vectors = vectorizer.fit_transform(df['Genre'])

# Calculate similarity matrix between all shows/movies
similarity = cosine_similarity(genre_vectors, genre_vectors)

# Recommendation function
def recommend_show(name, dataframe, similarity_matrix):
    name_lower = name.lower()  # convert user input to lowercase
    if name_lower not in dataframe['Name_lower'].values:
        return ["Sorry, this web series/movie is not in the list."]

    idx = dataframe[dataframe['Name_lower'] == name_lower].index[0]
    sim_scores = list(enumerate(similarity_matrix[idx]))
    sim_scores = sorted(sim_scores, key=lambda x: x[1], reverse=True)[1:4]

    recommendations = [dataframe['Name'].iloc[i[0]] for i in sim_scores]
    return recommendations

# Get user input
user_choice = input("Enter a movie or web series name: ")

print(f"\nIf you liked '{user_choice}', you might also enjoy:")
for suggestion in recommend_show(user_choice, df, similarity):
    print(f"- {suggestion}")

