<p align="center">   <b>A Smart Movie Discovery Platform Powered by Machine Learning</b> </p>

<p align="center">   <img src="https://img.shields.io/badge/Python-3.x-blue?logo=python" />   <img src="https://img.shields.io/badge/Machine%20Learning-Scikit--learn-orange" />   <img src="https://img.shields.io/badge/Framework-Streamlit-red?logo=streamlit" />   <img src="https://img.shields.io/badge/Status-In%20Development-yellow" /> </p>
Movie Recommendation System is a machine learning-based application designed to help users discover movies based on their interests, genres, and ratings.

The system uses content-based filtering and collaborative filtering techniques to provide relevant movie recommendations.

Our goal is to make movie discovery easier, smarter, and more personalized.
- 🔍 Movie Search: Search movies by their titles.
- 🎥 Similar Movies: Get 10 similar movie recommendations.
- 🎭 Genre Exploration: Explore movies based on different genres.
- ⭐ Top Rated Movies: Discover highly rated movies.
- 🤖 Smart Recommendations: Get recommendations using movie genres and user ratings.
Technology	Purpose
Python	Core Programming Language
Pandas	Data Processing
NumPy	Numerical Operations
Scikit-learn	Machine Learning Algorithms
Streamlit	Interactive Web Application
MovieLens Small	Movie Dataset
Git & GitHub	Version Control and Collaboration
The project is divided into four major modules:

1. Data Engineering & Preprocessing
- Dataset loading and cleaning.
- Handling missing and duplicate values.
- Preparing structured movie and rating data.
2. Machine Learning & Recommendation Engine
- Movie search functionality.
- Content-based filtering.
- Collaborative filtering.
- Cosine similarity and ranking.
3. System Architecture & Integration
- Defining common input and output formats.
- Connecting individual modules.
- Managing the recommendation service.
- GitHub collaboration and integration.
4. Frontend, Testing & Documentation
- Streamlit application development.
- User interface design.
- Application testing.
- Project documentation.
```
Movie-Recommendation-System/
│
├── data/
│
├── src/
│   ├── data_loader.py
│   ├── preprocessing.py
│   ├── search.py
│   ├── content_based.py
│   ├── collaborative.py
│   ├── ranking.py
│   ├── contracts.py
│   └── recommendation_service.py
│
├── tests/
│
├── app.py
├── requirements.txt
└── README.md
```
1. Clone the repository
```
git clone https://github.com/YOUR_USERNAME/Movie-Recommendation-System.git
```
2. Navigate to the project directory
```
cd Movie-Recommendation-System
```
3. Create a virtual environment
```
python -m venv venv
```
4. Activate the environment

Windows:
```
venv\Scripts\activate
```
5. Install dependencies
```
pip install -r requirements.txt
```
6. Run the application
```
streamlit run app.py
```
Member	Responsibility
Aashi Sharma	System Architecture & Integration
Krishna Gupta	Machine Learning & Recommendation Engine
Jalkiran	Data Engineering & Preprocessing
Amiksha	Frontend, Testing & Documentation
- Personalized user-based recommendations.
- Improved recommendation accuracy.
- Movie posters and additional movie details.
- Enhanced user interface.
- More advanced recommendation algorithms.
🚧 Currently Under Development
<p align="center">   Made with ❤️ by Team Movie Recommendation System </p>
