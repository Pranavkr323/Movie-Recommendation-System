# 🎬 Movie Recommendation System

A content-based movie recommendation system built using **Python and Streamlit** that recommends movies similar to a user's selected movie.

The application uses movie metadata, text vectorization, and a precomputed similarity matrix to find movies with similar characteristics. It also integrates with the **TMDB API** to dynamically fetch movie posters.

## ✨ Features

- Explore and select movies from a dataset of 5,000 movies.
- Get five movie recommendations based on your selection.
- Content-based filtering using movie metadata.
- Similarity-based ranking using a precomputed similarity matrix.
- Dynamic movie poster fetching through the TMDB API.
- Interactive web interface built with Streamlit.
- Cached API responses for improved performance.
- Automatic retries, timeouts, and error handling for TMDB requests.

## 🖼️ Application Preview

### Home Screen

![Home Screen](screenshots/home.png)

## 🚀 Live Demo

**Try the application:** [Movie Recommendation System](https://pranavkr323-movie-recommendation-system-app-zork52.streamlit.app/)

Explore the application by selecting a movie and getting five similar movie recommendations with their posters.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Web application interface |
| Pandas | Data manipulation and preprocessing |
| NumPy | Numerical operations |
| Scikit-learn | Text vectorization and similarity calculations |
| NLTK | Text preprocessing and stemming |
| Requests | TMDB API integration |
| Pickle | Saving and loading precomputed data |
| TMDB API | Movie details and poster images |

## 📁 Project Structure

```text
Movie-Recommendation-System/
│
├── Notebook/
│   ├── preprocessing.ipynb
│   ├── tmdb_5000_credits.csv
│   └── tmdb_5000_movies.csv
│
├── screenshots/
│   ├── home.png
│   └── recommendations.png
│
├── app.py
├── fetch_posters.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

**Note:** The generated `movies.pkl` and `similarity.pkl` files are excluded from GitHub because of their size. They are generated locally by running the preprocessing notebook.

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Pranavkr323/Movie-Recommendation-System.git

cd Movie-Recommendation-System
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate the environment:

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

You will also need Jupyter Notebook to run the preprocessing notebook if it is not already installed:

```bash
pip install notebook
```

### 4. Generate the recommendation data

Open the preprocessing notebook:

```bash
jupyter notebook Notebook/preprocessing.ipynb
```

Run all the cells in the notebook.

This generates the following files:

- `movies.pkl` – Processed movie dataset.
- `similarity.pkl` – Precomputed movie similarity matrix.

Make sure both generated files are placed in the project root directory, alongside `app.py`.

### 5. Configure TMDB API credentials

Create a `.env` file in the project root:

```env
API_KEY=your_tmdb_read_access_token
```

Obtain your TMDB API credentials from:

[TMDB Developer API](https://developer.themoviedb.org/docs/getting-started)

The application uses the TMDB API Read Access Token for authenticated requests.

**Important:** Never commit your `.env` file or expose your API credentials publicly.

### 6. Run the application

```bash
streamlit run app.py
```

Open the application in your browser:

```text
http://localhost:8501
```

## 🔍 How It Works

The recommendation system follows a content-based filtering approach.

1. **Data Collection:** Movie information is obtained from the TMDB 5000 Movies and Credits datasets.
2. **Data Preprocessing:** Relevant movie attributes, including overviews, genres, keywords, cast, and crew, are processed.
3. **Feature Extraction:** Text data is combined into a tags column and processed using text preprocessing techniques.
4. **Vectorization:** Movie tags are converted into numerical representations using CountVectorizer.
5. **Similarity Calculation:** Similarity scores between movies are calculated to identify movies with related content.
6. **Recommendation:** When a user selects a movie, the system ranks other movies based on their similarity scores and returns the top five recommendations.
7. **Poster Fetching:** The TMDB API is used to retrieve poster images for the recommended movies.

## 🔑 API Integration

This project uses the [The Movie Database (TMDB) API](https://developer.themoviedb.org/) to retrieve movie details and poster paths.

Recommendations are generated locally using the precomputed similarity matrix, while poster images are fetched dynamically from TMDB.

## 🚀 Future Improvements

- Improve recommendation accuracy.
- Display additional movie information such as ratings, genres, and release dates.
- Improve the user interface and experience.
- Add search functionality and more filtering options.
- Deploy the application publicly.

## 🙌 Acknowledgements

- [TMDB](https://www.themoviedb.org/) for providing movie information and poster images.
- [Streamlit](https://streamlit.io/) for the application framework.
- The creators of the TMDB 5000 Movie Dataset.

---

**Disclaimer:** This project is developed for educational purposes. It is not affiliated with, endorsed, or certified by TMDB. This product uses the TMDB API but is not endorsed or certified by TMDB.
