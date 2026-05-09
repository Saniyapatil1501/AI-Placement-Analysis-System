# 🎓 AI-Based Campus Placement Prediction System

![Python](https://img.shields.io/badge/Python-3.8%2B-blue?style=for-the-badge&logo=python)
![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-Machine%20Learning-F7931E?style=for-the-badge&logo=scikit-learn)
![Streamlit](https://img.shields.io/badge/Streamlit-Web%20App-FF4B4B?style=for-the-badge&logo=streamlit)
![Pandas](https://img.shields.io/badge/Pandas-Data%20Analysis-150458?style=for-the-badge&logo=pandas)

## 📌 Project Overview
The **Campus Placement Prediction System** is an end-to-end Machine Learning application designed to predict the likelihood of a student securing a campus placement. By analyzing academic metrics (like CGPA and backlogs) and practical skill scores (such as technical and communication skills), the model provides a probability score and a final prediction to help students gauge their placement readiness.

## ✨ Features
- **Exploratory Data Analysis (EDA):** Insights into data distributions and feature correlations using Seaborn heatmaps.
- **Model Comparison:** Trained and evaluated multiple algorithms including Logistic Regression, KNN, SVM, Decision Tree, Random Forest, and Naive Bayes.
- **Accurate Predictions:** Utilizes a tuned **Random Forest Classifier** as the final predictive model.
- **Interactive UI:** A modern, customized Streamlit web interface for real-time predictions.
- **Dynamic Feedback:** Real-time probability calculation and visual progress bars.

## 🛠️ Tech Stack
- **Programming Language:** Python
- **Data Manipulation & Analysis:** Pandas, NumPy
- **Data Visualization:** Matplotlib, Seaborn
- **Machine Learning:** Scikit-learn
- **Model Serialization:** Joblib
- **Web Application Framework:** Streamlit

## 🔄 Workflow Explanation
1. **Data Generation & Processing:** Created a realistic dataset of 1500 records encompassing various student features. 
2. **EDA:** Analyzed the dataset to visualize placement status distribution and feature correlations.
3. **Model Training:** Split the data (80% training, 20% testing) and trained multiple classifiers to establish a performance baseline.
4. **Evaluation:** Compared models based on Accuracy Score. Random Forest was selected for its robust performance on the feature set.
5. **Deployment:** Serialized the best model using `joblib` and integrated it into a responsive Streamlit web application.

## 🚀 Local Setup & Installation Guide

### Prerequisites
Make sure you have Python installed on your machine. 

### 1. Clone the Repository
```bash
git clone https://github.com/yourusername/your-repo-name.git
cd your-repo-name
```

### 2. Create a Virtual Environment (Optional but recommended)
```bash
python -m venv venv
# On Windows use: venv\Scripts\activate
# On Mac/Linux use: source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Train the Model (If not using pre-trained)
Open the Jupyter Notebook and run all cells to generate the dataset and the `placement_model.pkl` file. The pre-trained model might already be included in the repository.

### 5. Run the Streamlit Application
```bash
streamlit run app.py
```
This will start the local server and open the app in your default web browser at `http://localhost:8501`.

## 🔮 Future Improvements
- **Real Dataset Integration:** Replace synthetic data with a real-world placement dataset for enhanced practical accuracy.
- **Hyperparameter Tuning:** Implement Grid Search or Random Search to further optimize the Random Forest model.
- **Cloud Deployment:** Deploy the application to cloud platforms like Streamlit Community Cloud, Render, or AWS.
- **Feature Engineering:** Include additional parameters like specific domain knowledge scores or coding platform ranks (e.g., LeetCode, HackerRank).

## 📄 License
This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
