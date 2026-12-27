
import streamlit as st
import requests
import os
from dotenv import load_dotenv
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

load_dotenv()

API_KEY = os.getenv("API_KEY")

try:
    API_KEY = st.secrets["API_KEY"]
except (KeyError, st.errors.StreamlitSecretNotFoundError):
    pass


retry_strategy = Retry(
    total=3,
    connect=3,
    read=3,
    status=3,
    backoff_factor=0.5,
    status_forcelist=[429, 500, 502, 503, 504],
    allowed_methods=["GET"],
    respect_retry_after_header=True
)

session = requests.Session()

adapter = HTTPAdapter(max_retries=retry_strategy)
session.mount("https://", adapter)


@st.cache_data(ttl=86400)
def _fetch_poster(movie_id):

    if not API_KEY:
        raise ValueError("TMDB API key is missing")

    url = f"https://api.themoviedb.org/3/movie/{movie_id}"

    headers = {
        "Authorization": f"Bearer {API_KEY}"
    }

    response = session.get(
        url,
        headers=headers,
        timeout=(5, 15)
    )

    response.raise_for_status()

    data = response.json()

    poster_path = data.get("poster_path")

    if not poster_path:
        return None

    return f"https://image.tmdb.org/t/p/w500{poster_path}"


def fetch(movie_id):

    try:
        return _fetch_poster(movie_id)

    except requests.exceptions.RequestException as e:
        print(f"TMDB request failed for movie {movie_id}: {e}")
        return None

    except (ValueError, TypeError) as e:
        print(f"TMDB response error for movie {movie_id}: {e}")
        return None
