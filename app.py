import streamlit as st
import pickle
import requests
from pathlib import Path
from fetch_posters import fetch

st.set_page_config(
    page_title="Movie Recommender",
    page_icon="🎬",
    layout="wide"
)

MOVIES_URL = "https://github.com/Pranavkr323/Movie-Recommendation-System/releases/download/v1.0.0/movies.pkl"

SIMILARITY_URL = "https://github.com/Pranavkr323/Movie-Recommendation-System/releases/download/v1.0.0/similarity.pkl"


def download_file(url, file_path):

    if file_path.exists():
        return

    temp_path = file_path.with_suffix(file_path.suffix + ".part")

    try:
        with requests.get(
            url,
            stream=True,
            timeout=(10, 120)
        ) as response:

            response.raise_for_status()

            with open(temp_path, "wb") as file:
                for chunk in response.iter_content(
                    chunk_size=1024 * 1024
                ):
                    if chunk:
                        file.write(chunk)

        temp_path.replace(file_path)

    finally:
        if temp_path.exists():
            temp_path.unlink()

@st.cache_resource
def load_data():

    base_dir = Path(__file__).parent

    movies_path = base_dir / "movies.pkl"
    similarity_path = base_dir / "similarity.pkl"

    download_file(MOVIES_URL, movies_path)
    download_file(SIMILARITY_URL, similarity_path)

    with open(movies_path, "rb") as file:
        movies = pickle.load(file)

    with open(similarity_path, "rb") as file:
        similarity = pickle.load(file)

    return movies, similarity


try:
    movies, similarity = load_data()

except Exception as e:
    st.error(f"Unable to load recommendation data: {e}")
    st.stop()

# Recommendation function
def recommend(movie):
    index = movies[movies['title'] == movie].index[0]

    distances = sorted(
        list(enumerate(similarity[index])),
        reverse=True,
        key=lambda x: x[1]
    )

    recommendations = []

    for i in distances[1:6]:
        recommendations.append(movies.iloc[i[0]].title)

    return recommendations


# Streamlit frontend

st.title("🎬 Movie Recommender System")
st.write("Discover movies similar to your favourites.")

selected_movie = st.selectbox(
    "Select a movie",
    movies['title'].values
)

if st.button("Recommend Movies"):
    recommendations = recommend(selected_movie)

    st.subheader("You might also like:")

    cols = st.columns(5)

    for i, movie in enumerate(recommendations):

        with cols[i]:

            movie_id = movies[movies['title'] == movie]['movie_id'].values[0]

            poster = fetch(movie_id)

            if poster:
                st.image(poster, width='stretch')
            else:
                st.write("Poster unavailable")

            st.markdown(f"**{movie}**")
