import requests
import streamlit as st
import pickle
import pandas as pd
import time

# -------- PAGE CONFIG --------
st.set_page_config(page_title="Movie Recommendation", page_icon="🎬")

# -------- STYLE --------
st.markdown("""
<style>

/* Main app background */
[data-testid="stAppViewContainer"] {
    background-color: #000000;
}

/* Sidebar background */
[data-testid="stSidebar"] {
    background-color: #000000;
}

/* Force ALL text to white */
html, body, [class*="css"]  {
    color: white !important;
}

/* Fix selectbox text */
div[data-baseweb="select"] > div {
    color: white !important;
    background-color: #111 !important;
}

/* Button styling */
.stButton>button {
    background-color: #ff4b4b;
    color: white;
    border-radius: 10px;
    height: 3em;
    width: 100%;
}

</style>
""", unsafe_allow_html=True)
# -------- LOAD DATA --------
movies_dict = pickle.load(open('movie_dict.pkl', 'rb'))
movies = pd.DataFrame(movies_dict)

similarity = pickle.load(open('similarity.pkl', 'rb'))

# -------- FETCH POSTER (OPTIMIZED) --------
@st.cache_data
def fetch_poster(movie_id):
    try:
        url = f"https://api.themoviedb.org/3/movie/{movie_id}?api_key=881c84e5ac6e43fc78fbdfd74bca0197"
        headers = {"User-Agent": "Mozilla/5.0"}

        response = requests.get(url, headers=headers, timeout=10)
        data = response.json()

        # Handle missing poster
        if 'poster_path' in data and data['poster_path']:
            return "https://image.tmdb.org/t/p/w500/" + data['poster_path']
        else:
            return "https://upload.wikimedia.org/wikipedia/commons/6/65/No-Image-Placeholder.svg"

    except:
         return "https://via.placeholder.com/500x750?text=Error"




# -------- RECOMMEND FUNCTION --------
def recommend(movie):
    movie_index = movies[movies['title'] == movie].index[0]
    distances = similarity[movie_index]

    movies_list = sorted(
        list(enumerate(distances)),
        reverse=True,
        key=lambda x: x[1]
    )[1:6]

    recommended_movies = []
    recommended_posters = []

    for i in movies_list:
        movie_id = movies.iloc[i[0]].movie_id

        recommended_movies.append(movies.iloc[i[0]].title)
        recommended_posters.append(fetch_poster(movie_id))

        time.sleep(0.2)  # prevent too many requests

    return recommended_movies, recommended_posters

# -------- UI --------
st.title('🎬 Movie Recommendation System')

selected_movie_name = st.selectbox(
    'Type a movie:',
    movies['title'].values
)

if st.button('Show Recommendation'):
    names, posters = recommend(selected_movie_name)

    col1, col2, col3, col4, col5 = st.columns(5)

    with col1:
        st.markdown(f"<p style='color:white; text-align:center; font-weight:bold;'>{names[0]}</p>",
                    unsafe_allow_html=True)
        st.image(posters[0])

    with col2:
        st.markdown(f"<p style='color:white; text-align:center; font-weight:bold;'>{names[1]}</p>",
                    unsafe_allow_html=True)
        st.image(posters[1])

    with col3:
        st.markdown(f"<p style='color:white; text-align:center; font-weight:bold;'>{names[2]}</p>",
                    unsafe_allow_html=True)
        st.image(posters[2])

    with col4:
        st.markdown(f"<p style='color:white; text-align:center; font-weight:bold;'>{names[3]}</p>",
                    unsafe_allow_html=True)
        st.image(posters[3])

    with col5:
        st.markdown(f"<p style='color:white; text-align:center; font-weight:bold;'>{names[4]}</p>",
                    unsafe_allow_html=True)
        st.image(posters[4])