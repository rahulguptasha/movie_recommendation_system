import streamlit as st
import pickle
import time
from recommender import recommend
from streamlit.components.v1 import html

# ---------------- Page Configuration ---------------- #

st.set_page_config(
    page_title="🎬 CineMatch AI",
    page_icon="🎥",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ---------------- Load Data ---------------- #

try:
    movies = pickle.load(open("movie_list.pkl", "rb"))
except Exception as e:
    st.error(f"Error loading movie_list.pkl: {e}")
    st.stop()

# ---------------- CSS ---------------- #

with open("style.css") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

# ---------------- JavaScript ---------------- #

html("""
<script>
document.body.style.scrollBehavior="smooth";
</script>
""")

# ---------------- Hero Section ---------------- #

st.markdown("""
<div class="hero">

<h1>🎬 CineMatch AI</h1>

<p>Discover Movies You'll Love Using Machine Learning</p>

</div>
""", unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# ---------------- Search ---------------- #

movie = st.selectbox(
    "🔍 Search Your Favourite Movie",
    movies["title"].values
)

st.markdown("<br>", unsafe_allow_html=True)

# ---------------- Button ---------------- #

col1, col2, col3 = st.columns([1,2,1])

with col2:

    if st.button("🍿 Recommend Movies"):

        with st.spinner("Finding Similar Movies..."):

            time.sleep(1)

            recommendations = recommend(movie)

        st.markdown("## 🎥 Recommended Movies")

        cols = st.columns(5)

        for i, name in enumerate(recommendations):

            with cols[i]:

                st.markdown(f"""
                <div class="movie-card">

                <img src="https://placehold.co/300x450/111111/FFFFFF?text=Movie"
                class="poster">

                <h4>{name}</h4>

                </div>
                """, unsafe_allow_html=True)

st.markdown("<br><br>", unsafe_allow_html=True)

# ---------------- Footer ---------------- #

st.markdown("""
<hr>

<div class="footer">

Made with ❤️ using Streamlit • Python • Machine Learning

</div>
""", unsafe_allow_html=True)