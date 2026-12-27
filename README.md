# 🎬 Movie Recommendation System

A content-based movie recommendation system built using Python and Streamlit that recommends movies similar to a user's selected movie.

The application uses movie metadata and a precomputed similarity matrix to identify similar movies. It also integrates with the TMDB API to fetch movie posters dynamically.

## ✨ Features

- Search and select movies from a collection of 5,000 movies.
- Content-based movie recommendations.
- Similarity-based ranking using a precomputed similarity matrix.
- Dynamic movie poster fetching using the TMDB API.
- Interactive frontend built with Streamlit.
- Cached API responses for improved performance.
- Automatic retries and error handling for TMDB requests.

## 🛠️ Tech Stack

- **Language:** Python
- **Frontend:** Streamlit
- **Libraries:** Pandas, NumPy, Requests
- **API:** The Movie Database (TMDB)
- **Recommendation:** Content-Based Filtering
- **Data Storage:** Pickle

## 📁 Project Structure

```text
Movie-Recommendation-System/
│
├── app.py
├── fetch_posters.py
├── movies.pkl
├── similarity.pkl
├── requirements.txt
├── README.md
└── .gitignore
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd Movie-Recommendation-System
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it:

**Windows:**
```bash
venv\Scripts\activate
```

**Linux/macOS:**
```bash
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure TMDB API Key

Create a `.env` file in the project root:

```env
API_KEY=your_tmdb_read_access_token
```

Obtain your API credentials from [TMDB](https://www.themoviedb.org/).

### 5. Run the application

```bash
streamlit run app.py
```

The application will be available at:

`http://localhost:8501`

## 🖼️ Application Preview

<!-- Add application screenshots here -->

## 🔑 API Integration

This project uses the TMDB API to retrieve movie details and poster paths.

Movie recommendations are generated locally using the precomputed similarity matrix, while poster images are fetched dynamically from TMDB.

## 📌 Future Improvements

- Improve recommendation accuracy.
- Add movie details such as ratings, genres and release dates.
- Improve UI and user experience.
- Deploy the application publicly.

## 🙌 Acknowledgements

- [The Movie Database (TMDB)](https://www.themoviedb.org/) for movie information and poster images.
- Streamlit for the application framework.

---

**Note:** This project is intended for educational purposes and is not affiliated with or endorsed by TMDB.
