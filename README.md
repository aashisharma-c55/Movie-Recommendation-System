# 🎬 Movie Recommendation System

\<p align="center">
&#x20; \<b>A Smart Movie Discovery Platform Powered by Machine Learning\</b>
\</p>

\<p align="center">
&#x20; \<img src="[https://img.shields.io/badge/Python-3.x-blue?logo=python](https://img.shields.io/badge/Python-3.x-blue?logo=python)" />
&#x20; \<img src="[https://img.shields.io/badge/Machine%20Learning-Scikit--learn-orange](https://img.shields.io/badge/Machine%20Learning-Scikit--learn-orange)" />
&#x20; \<img src="[https://img.shields.io/badge/Framework-Streamlit-red?logo=streamlit](https://img.shields.io/badge/Framework-Streamlit-red?logo=streamlit)" />
&#x20; \<img src="[https://img.shields.io/badge/Status-In%20Development-yellow](https://img.shields.io/badge/Status-In%20Development-yellow)" />
\</p>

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
- 🎬 Display movie information through an interactive Streamlit interface.

## 🛠️ Tech Stack

| Technology      | Purpose                                      |
| --------------- | -------------------------------------------- |
| Python          | Main programming language                    |
| Pandas          | Data loading, cleaning and manipulation      |
| NumPy           | Numerical operations                         |
| Scikit-learn    | Machine learning and similarity calculations |
| Streamlit       | Interactive web application                  |
| MovieLens Small | Movie and ratings dataset                    |
| Git & GitHub    | Version control and collaboration            |
| Pytest          | Testing                                      |
| HTML & CSS      | UI styling                                   |

## 🏗️ Project Architecture

The project is divided into four modules, with each team member responsible for a specific part of the system.

### 👩‍💻 Member 1 — Data Engineering & Preprocessing

**Team Member:** Jalkiran

**Technologies:** Python, Pandas, NumPy, Jupyter Notebook

**Files:**

- `src/data_loader.py`
- `src/preprocessing.py`
- `notebooks/data_analysis.ipynb`

**Responsibilities:**

- Download and understand the MovieLens dataset.
- Load movies and ratings CSV files.
- Handle missing and duplicate values.
- Clean and organize movie and rating data.
- Convert genres into a usable format.
- Perform exploratory data analysis.
- Prepare structured data for the recommendation engine.
- Generate and load processed datasets.

**Input:** `movies.csv`, `ratings.csv`

**Output:**

- `processed_movies.csv`
- `processed_ratings.csv`
- Cleaned `movies_df` and `ratings_df`.

---

### 🤖 Member 2 — Machine Learning & Recommendation Engine

**Team Member:** Krishna Gupta

**Technologies:** Python, Pandas, NumPy, Scikit-learn

**Files:**

- `src/search.py`
- `src/content_based.py`
- `src/collaborative.py`
- `src/ranking.py`

**Responsibilities:**

- Implement movie search functionality.
- Convert movie genres into numerical features.
- Calculate movie similarity using cosine similarity.
- Recommend 10 similar movies.
- Implement collaborative filtering using user ratings.
- Calculate average movie ratings.
- Implement top-rated movie ranking.
- Implement genre-based filtering.
- Improve recommendation performance and accuracy.

**Input:** Cleaned `movies_df`, `ratings_df`, movie ID or search query.

**Output:** Movie search results and recommendation results containing movie ID, title, genres and recommendation score.

---

### ⚙️ Member 3 — System Architecture & Integration

**Team Member:** Aashi Sharma

**Technologies:** Python, Git, GitHub

**Files:**

- `src/contracts.py`
- `src/recommendation_service.py`
- `src/module_contracts.md`

**Responsibilities:**

- Define the overall project architecture.
- Define common input and output formats for every module.
- Establish function names, parameters and return types.
- Ensure all modules follow the same data structure.
- Connect data processing with recommendation algorithms.
- Create a central service for frontend access.
- Coordinate GitHub branches and code integration.
- Resolve compatibility issues between modules.
- Test integration between recommendation modules.

**Input:** Cleaned data from Member 1 and recommendation functions from Member 2.

**Output:** Common service functions for movie search, recommendations, genre filtering and top-rated movies.

---

### 🎨 Member 4 — Frontend, Testing & Documentation

**Team Member:** Amiksha

**Technologies:** Python, Streamlit, HTML, CSS, Pytest

**Files:**

- `ui/home.py`
- `ui/components.py`
- `tests/test_app.py`
- `app.py`

**Responsibilities:**

- Develop the Streamlit homepage.
- Create a welcoming movie discovery interface.
- Build reusable movie card components.
- Display movie title, genre, rating and year.
- Create reusable section headings.
- Develop the frontend application structure.
- Display movie search and recommendation results.
- Write basic application tests.
- Prepare project documentation and presentation.

**Input:** Movie data and recommendation service functions.

**Output:** A Streamlit-based movie discovery interface with reusable UI components and application tests.

## 🔄 How The System Works

1. **Data Collection:** MovieLens movies and ratings datasets are loaded.
2. **Data Preprocessing:** Missing values and duplicates are handled, and genres are converted into a usable format.
3. **Processed Data Storage:** Cleaned datasets are saved for further use.
4. **Recommendation Engine:** Machine learning algorithms calculate movie similarities and recommendations.
5. **System Integration:** All modules are connected through a common recommendation service.
6. **Frontend:** Streamlit displays movie search results and recommendations to users.

## 📂 Project Structure

```text
Movie-Recommendation-System/
│
├── data/
│   ├── movies.csv
│   ├── ratings.csv
│   ├── processed_movies.csv
│   └── processed_ratings.csv
│
├── notebooks/
│   ├── data_analysis.ipynb
│   └── exploration.ipynb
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
├── ui/
│   ├── home.py
│   └── components.py
│
├── tests/
│   ├── __init__.py
│   ├── test_content_based.py
│   ├── test_recommendation_service.py
│   ├── test_search_module.py
│   └── test_app.py
│
├── app.py
├── requirements.txt
└── README.md
```

## ⚙️ Installation & Setup

**1. Clone the repository**

```bash
git clone https://github.com/aashisharma-c55/Movie-Recommendation-System.git
```

**2. Navigate to the project directory**

```bash
cd Movie-Recommendation-System
```

**3. Create a virtual environment**

```bash
python -m venv venv
```

**4. Activate the virtual environment**

Windows:

```bash
venv\Scripts\activate
```

**5. Install dependencies**

```bash
pip install -r requirements.txt
```

**6. Run the application**

```bash
streamlit run app.py
```

## 🧪 Testing

The project uses Pytest to test individual modules and recommendation functionality.

Run all tests using:

```bash
pytest -v
```

## 🚀 Future Improvements

- Personalized user-based recommendations.
- Improved recommendation accuracy.
- Movie posters and additional movie information.
- Enhanced user interface.
- Advanced recommendation algorithms.
- Better personalization based on user preferences.

## 📌 Project Status

🚧 **Currently Under Development**

---

\<p align="center">   Made with ❤️ by Team Movie Recommendation System \</p>
