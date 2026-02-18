🍽️ Swiggy Restaurant Recommendation System


Project Overview
This project is a content-based Restaurant Recommendation System built using real Swiggy restaurant data. The system recommends similar restaurants to users based on their preferences such as city, cuisine, rating, and cost. It uses data preprocessing, One-Hot Encoding, and Cosine Similarity to generate accurate and relevant restaurant recommendations through an interactive Streamlit web application.
The application is designed to be user-friendly, reproducible, and aligned with real-world recommendation system practices used in food delivery platforms.
________________________________________
Problem Statement
The objective is to build a recommendation system based on restaurant data provided in a CSV file. The system should recommend restaurants to users based on input features such as:
•	City
•	Cuisine
•	Rating
•	Cost
The application utilizes similarity measures to generate personalized recommendations and displays the results in an interactive Streamlit interface.
________________________________________
Domain
Recommendation Systems & Data Analytics
________________________________________
Skills Demonstrated
•	Data Cleaning & Preprocessing
•	One-Hot Encoding
•	Cosine Similarity (Similarity-Based Recommendation)
•	Feature Engineering
•	Streamlit Application Development
•	Model Evaluation & Validation
•	Reproducibility in Machine Learning
•	Python Programming
________________________________________
Dataset Information
Dataset Source: Swiggy Restaurant Dataset (CSV)
Original Columns:
•	id
•	name
•	city
•	rating
•	rating_count
•	cost
•	cuisine
•	lic_no
•	link
•	address
•	menu
Selected Features for Model:
•	Categorical: city, cuisine
•	Numerical: rating, rating_count, cost
________________________________________
Project Architecture
User Input (Streamlit UI)
        ↓
Data Filtering (City, Cuisine, Rating, Cost)
        ↓
Feature Encoding (One-Hot Encoding)
        ↓
Cosine Similarity Calculation
        ↓
Top-N Restaurant Recommendations
        ↓
Model Evaluation Metrics + Display Results
________________________________________
Step 1: Data Cleaning & Preprocessing
Data cleaning was performed to ensure high-quality input for the recommendation model.
Cleaning Steps Performed:
1.	Removed duplicate records
2.	Handled missing values in rating using city-wise mean
3.	Cleaned rating column (replaced '--' with NaN)
4.	Converted rating_count text values ("K", "Too Few Ratings") into numeric
5.	Filled missing rating_count with median
6.	Cleaned cost column (removed ₹ symbol and converted to float)
7.	Filled missing cost values using median
8.	Filled missing cuisine and name values
9.	Selected only relevant columns for modeling
10.	Reset index to maintain alignment between datasets
Output File:
data/cleaned_data.csv
________________________________________
Step 2: Data Encoding (Feature Engineering)
Categorical variables were transformed using One-Hot Encoding to convert them into numerical format required for similarity computation.
Encoding Details:
•	Encoder Used: OneHotEncoder (scikit-learn)
•	Columns Encoded: city, cuisine
•	Numerical Features Added: rating, rating_count, cost
•	Handle Unknown Categories: Enabled (handle_unknown='ignore')
Generated Files:
•	data/encoded_data.csv → Fully numeric dataset
•	models/encoder.pkl → Saved encoder for reproducibility and Streamlit use

Important Design Decision:
Index alignment between cleaned_data.csv and encoded_data.csv was strictly maintained to ensure correct mapping of recommendations.
________________________________________
Step 3: Recommendation Methodology
This project uses a similarity-based recommendation system powered by Cosine Similarity.
Why Cosine Similarity?
•	Works well with high-dimensional encoded data
•	Measures similarity between restaurant feature vectors
•	Widely used in real-world recommender systems
•	Efficient and interpretable
Recommendation Logic:
1.	Filter restaurants based on user preferences
2.	Encode filtered data into numerical feature matrix
3.	Select a reference restaurant (reproducible random selection)
4.	Compute cosine similarity between reference and all filtered restaurants
5.	Rank restaurants by similarity score
6.	Exclude the reference restaurant itself
7.	Display Top-N most similar restaurants
________________________________________
Step 4: Model Evaluation & Validation
To satisfy testing and validation requirements, a dedicated evaluation module was implemented.
Evaluation Metrics Used:
•	Average City Match Score
•	Average Cuisine Match Score
•	Average Cosine Similarity Score
•	Evaluation Sample Size Tracking
Validation Features:
•	Reproducibility using fixed random seed (42)
•	Random sampling for unbiased evaluation
•	Numeric-only feature validation
•	Robust NaN handling
This ensures the model is reliable, consistent, and academically valid.
________________________________________
Step 5: Streamlit Application
An interactive Streamlit web app was developed to provide a user-friendly recommendation interface.
App Features:
•	City selection dropdown
•	Cuisine selection dropdown
•	Minimum rating slider
•	Maximum cost slider (₹0–₹2000)
•	Number of recommendations control
•	Strict filtering system
•	AI-based similarity recommendations
•	Reference restaurant display
•	Validation metrics dashboard
UI Highlights:
•	Clean sidebar filters
•	Wide layout for better visualization
•	Cached data loading for performance
•	Reproducible results using fixed random seed
________________________________________
Results & Insights
•	High similarity scores indicate strong recommendation relevance
•	Strict filtering improves personalization
•	City match score confirms geographic relevance
•	Cuisine match score validates taste-based recommendations
•	System performs efficiently even on large datasets (100K+ records)
________________________________________


Testing & Reproducibility
Testing and validation were implemented as per project guidelines:
•	Random seed fixed (np.random.seed(42))
•	Evaluation script for model validation
•	Logging of validation metrics
•	Consistent results across multiple runs
________________________________________
Project Folder Structure
Swiggy-Recommendation-System/
│
├── data/
│   ├── swiggy.csv
│   ├── cleaned_data.csv
│   └── encoded_data.csv
│
├── models/
│   └── encoder.pkl
│
├── app.py
├── evaluation.py
├── Load & clean data.ipynb
├── encoding.ipynb
├── requirements.txt
└── README.md
________________________________________
How to Run the Project
Step 1: Install Dependencies
pip install -r requirements.txt
Step 2: Run Streamlit App
streamlit run app.py________________________________________
Business Use Cases
•	Personalized food recommendations for users
•	Improved customer experience in food delivery apps
•	Market trend analysis based on cuisine and city
•	Targeted marketing for restaurant platforms
•	Decision support for users exploring new restaurants
________________________________________
Project Deliverables
•	Source Code (Python Scripts)
•	Cleaned Dataset (cleaned_data.csv)
•	Encoded Dataset (encoded_data.csv)
•	Encoder Model (encoder.pkl)
•	Streamlit Application (app.py)
•	Evaluation Module (evaluation.py)
•	Final Report & Documentation
________________________________________
Technologies Used
•	Python
•	Pandas
•	NumPy
•	Scikit-learn
•	Streamlit
•	Pickle
________________________________________
Future Improvements
•	Add K-Means clustering for hybrid recommendations
•	Deploy application on Streamlit Cloud
•	Add restaurant images and links
•	Implement user history-based recommendations
•	Integrate real-time API data
________________________________________
Conclusion
This project successfully builds a scalable, reproducible, and user-friendly restaurant recommendation system using data preprocessing, One-Hot Encoding, and Cosine Similarity. The solution satisfies all project requirements including data cleaning, encoding, similarity-based recommendations, model validation, and Streamlit deployment, making it suitable for academic submission and real-world applications.

