
import streamlit as st
import pickle
from fetch_posters import fetch

# Load movie data and similarity matrix
movies = pickle.load(open('movies.pkl', 'rb'))
similarity = pickle.load(open('similarity.pkl', 'rb'))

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
st.set_page_config(
    page_title="Movie Recommender",
    page_icon="🎬",
    layout="wide"
)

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
