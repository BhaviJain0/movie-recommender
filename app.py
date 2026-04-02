import streamlit as st
import pandas as pd
import pickle
import requests
import urllib3
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

def fetch_poster(movie_id):
    try:
        url = f"https://api.themoviedb.org/3/movie/{movie_id}?api_key=8265bd1679663a7ea12ac168da84d2e8&language=en-US"

        response = requests.get(url, verify=False)
        response.raise_for_status()

        data = response.json()

        poster_path = data.get('poster_path')

        if poster_path:
            return f"https://image.tmdb.org/t/p/w500{poster_path}"
        else:
            # fallback image
            return "https://via.placeholder.com/500x750?text=No+Poster"

    except Exception as e:
        print("Poster error:", e)
        return "https://via.placeholder.com/500x750?text=Error"
    
def recommend(movie):
    ind = movies[movies['title']==movie].index[0]
    x = sorted(enumerate(similarity[ind]), reverse=True, key=lambda x : x[1])[1:6]
    id_list = []
    for i in x:
        id_list.append(i[0])
    recommended_movies=[]
    recommended_movie_posters = []
    for i in id_list:
        recommended_movies.append(movies.iloc[i].title)
        recommended_movie_posters.append(fetch_poster(movies.iloc[i].id))
    return recommended_movies,recommended_movie_posters

movie_dict = pickle.load(open('movie_dict.pkl','rb'))
movies = pd.DataFrame(movie_dict)

st.title("MOVIE RECOMMENDER SYSTEM")
selected_movie_name = st.selectbox('Select movie name',movies['title'].values)
if st.button('Recommend'):
    with open("similarity.pkl","rb") as f:
        similarity = pickle.load(f)
    names,posters = recommend(selected_movie_name)
    cols = st.columns(5)
    for i in range(5):
        with cols[i]:
            st.text(names[i])
            st.image(posters[i])
        