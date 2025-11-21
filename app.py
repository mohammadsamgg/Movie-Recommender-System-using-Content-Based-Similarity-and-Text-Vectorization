import pickle
import streamlit as st
import requests

st.set_page_config(page_title="Movie Recommender", layout="wide")

def fetch_poster(movie_id):
    url = f"https://api.themoviedb.org/3/movie/{movie_id}?api_key=8265bd1679663a7ea12ac168da84d2e8&language=en-US"
    data = requests.get(url).json()
    poster_path = data['poster_path']
    return "https://image.tmdb.org/t/p/w500/" + poster_path

def recommend(movie):
    index = movies[movies['title'] == movie].index[0]
    distances = sorted(list(enumerate(similarity[index])), reverse=True, key=lambda x: x[1])
    recommended_movie_names = []
    recommended_movie_posters = []
    for i in distances[1:11]:
        movie_id = movies.iloc[i[0]].movie_id
        recommended_movie_posters.append(fetch_poster(movie_id))
        recommended_movie_names.append(movies.iloc[i[0]].title)
    return recommended_movie_names, recommended_movie_posters


st.header("Movie Recommender System")

movies = pickle.load(open('movie_list.pkl', 'rb'))
similarity = pickle.load(open('similarity.pkl', 'rb'))

movie_list = movies['title'].values
selected_movie = st.selectbox("Choose a movie:", movie_list)

if st.button("Show Recommendations"):
    recommended_movie_names, recommended_movie_posters = recommend(selected_movie)

    # Show posters in 2 rows of 5
    for row in range(0, 10, 5):
        cols = st.columns(5)
        for i, col in enumerate(cols):
            idx = row + i
            with col:
                st.image(recommended_movie_posters[idx], use_container_width=True)
                # Center the movie title using markdown
                st.markdown(f"<p style='text-align: center;'>{recommended_movie_names[idx]}</p>", unsafe_allow_html=True)