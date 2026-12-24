# 🎬 Movie Recommendation System

<p align="center">
  <b>A Smart Movie Discovery Platform Powered by Machine Learning</b>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.x-blue?logo=python" />
  <img src="https://img.shields.io/badge/Machine%20Learning-Scikit--learn-orange" />
  <img src="https://img.shields.io/badge/Framework-Streamlit-red?logo=streamlit" />
  <img src="https://img.shields.io/badge/Status-In%20Development-yellow" />
</p>

---

## 📌 About The Project

Movie Recommendation System is a machine learning-based application designed to help users discover movies based on their interests and similarities between movies.

The system uses movie genres, user ratings, content-based filtering and collaborative filtering techniques to generate relevant movie recommendations.

### 🎯 Features

- 🔍 Search for movies by title.
- 🎥 Get 10 similar movie recommendations.
- 🎭 Explore movies by genre.
- ⭐ View top-rated movies.
- 🤖 Get recommendations using movie genres and user ratings.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Pandas | Data loading, cleaning and manipulation |
| NumPy | Numerical operations |
| Scikit-learn | Machine learning and similarity calculations |
| Streamlit | Interactive web application |
| MovieLens Small | Movie and ratings dataset |
| Git & GitHub | Version control and collaboration |
| Pytest | Testing |

## 🏗️ Project Architecture

The project is divided into four modules, with each team member responsible for a specific part of the system.

### 👩‍💻 Member 1 — Data Engineering & Preprocessing

**Team Member:** Jalkiran

**Technologies:** Python, Pandas, NumPy, Jupyter Notebook

**Files:**
- `data_loader.py`
- `preprocessing.py`
- `data_analysis.ipynb`

**Responsibilities:**
- Download and understand the MovieLens dataset.
- Load movies and ratings CSV files.
- Handle missing and duplicate values.
- Clean and organize movie and rating data.
- Convert genres into a usable format.
- Perform exploratory data analysis.
- Prepare structured data for the recommendation engine.

**Input:** `movies.csv`, `ratings.csv`

**Output:** Cleaned `movies_df` and `ratings_df`.

---

### 🤖 Member 2 — Machine Learning & Recommendation Engine

**Team Member:** Krishna Gupta

**Technologies:** Python, Pandas, NumPy, Scikit-learn

**Files:**
- `search.py`
- `content_based.py`
- `collaborative.py`
- `ranking.py`

**Responsibilities:**
- Implement movie search functionality.
- Convert movie genres into numerical features.
- Calculate movie similarity using cosine similarity.
- Recommend 10 similar movies.
- Implement collaborative filtering using user ratings.
- Calculate average movie ratings.
- Implement top-rated movie ranking.
- Implement genre-based filtering.

**Input:** Cleaned `movies_df`, `ratings_df`, movie ID or search query.

**Output:** Standardized recommendation results containing movie ID, title, genres and recommendation score.

---

### ⚙️ Member 3 — System Architecture & Integration

**Team Member:** Aashi Sharma

**Technologies:** Python, Git, GitHub

**Files:**
- `contracts.py`
- `recommendation_service.py`
- `module_contracts.md`

**Responsibilities:**
- Define the overall project architecture.
- Define common input and output formats for every module.
- Establish function names, parameters and return types.
- Ensure all modules follow the same data structure.
- Connect data processing with recommendation algorithms.
- Create a central service for frontend access.
- Coordinate GitHub branches and code integration.
- Resolve compatibility issues between modules.

**Input:** Cleaned data from Member 1 and recommendation functions from Member 2.

**Output:** Common service functions for movie search, recommendations, genre filtering and top-rated movies.

---

### 🎨 Member 4 — Frontend, Testing & Documentation

**Team Member:** Amiksha

**Technologies:** Python, Streamlit, Pytest, GitHub

**Files:**
- `app.py`
- `ui/`
- `tests/`
- `README.md`

**Responsibilities:**
- Design and build the Streamlit application.
- Create a movie search interface.
- Display recommended movies.
- Create genre filters.
- Display top-rated movies.
- Handle invalid searches and empty results.
- Test individual modules and system integration.
- Prepare project documentation and presentation.

**Input:** Standardized functions and movie data from the integration module.

**Output:** A complete interactive Movie Recommendation System.

## 🔄 How The System Works

1. **Data Collection:** MovieLens dataset is loaded.
2. **Data Preprocessing:** Missing values and duplicates are handled.
3. **Recommendation Engine:** Machine learning algorithms calculate movie similarities and recommendations.
4. **System Integration:** All modules are connected through a common service.
5. **Frontend:** Streamlit displays the results to users.

## 📂 Project Structure

```text
Movie-Recommendation-System/
│
├── data/
│   ├── movies.csv
│   └── ratings.csv
│
├── src/
│   ├── data_loader.py
│   ├── preprocessing.py
│   ├── search.py
│   ├── content_based.py
│   ├── collaborative.py
│   ├── ranking.py
│   ├── contracts.py
│   ├── recommendation_service.py
│   └── module_contracts.md
│
├── notebooks/
│   └── data_analysis.ipynb
│
├── ui/
│
├── tests/
│
├── app.py
├── requirements.txt
└── README.md
```

## 📊 Dataset

This project uses the **MovieLens Small Dataset**, which contains movie information, genres and user ratings.

Dataset: [MovieLens](https://grouplens.org/datasets/movielens/latest/)

## ⚙️ Installation & Setup

**1. Clone the repository**

```bash
git clone https://github.com/YOUR_USERNAME/Movie-Recommendation-System.git
```

**2. Navigate to the project directory**

```bash
cd Movie-Recommendation-System
```

**3. Install dependencies**

```bash
pip install -r requirements.txt
```

**4. Run the application**

```bash
streamlit run app.py
```

## 🚀 Future Improvements

- Personalized user-based recommendations.
- Improved recommendation accuracy.
- Movie posters and additional movie information.
- Enhanced user interface.
- Advanced recommendation algorithms.

## 📌 Project Status

🚧 **Currently Under Development**

---

<p align="center">
  Made with ❤️ by Team Movie Recommendation System
</p>
