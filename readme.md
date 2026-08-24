# Urban Area Analyzer

Urban Area Analyzer is a beginner-friendly unsupervised machine learning project that uses clustering to group urban areas based on their environmental, traffic, population, transportation, and commercial characteristics.

The project allows users to enter information about an urban area and predicts its cluster along with a meaningful urban category.

## Features

* Exploratory Data Analysis (EDA)
* Urban-area feature analysis
* Best K selection for clustering
* K-Means clustering
* PCA for dimensionality reduction and visualization
* Cluster visualization
* Saved trained model for prediction
* User input validation
* Command-line prediction interface

## Dataset

The project uses `UrbanPlus_Dataset.csv`.

The main features include:

* Population density
* Traffic density
* Average speed
* Noise level
* Air quality index
* Pedestrian activity
* Public transport usage
* Commercial activity
* Green space ratio
* Parking pressure

## Machine Learning Workflow

```text
Dataset
   ↓
EDA
   ↓
Feature Selection
   ↓
Preprocessing
   ↓
Best K Selection
   ↓
K-Means Clustering
   ↓
PCA & Visualization
   ↓
Save Model
   ↓
User Input
   ↓
Cluster Prediction
```

The first two PCA components explain approximately 83.26% of the total variance.

## Project Structure

```text
Urban_Area Analyzer/
│ 
├── urban_clustering_env/ 
├── visualizations/ 
│ 
├── .gitignore 
├── cluster_centroids.csv 
├── cluster_predictor.py 
├── eda.ipynb 
├── functions.py 
├── main.py 
├── model.pkl 
├── readme.md 
├── requirements.txt 
├── select_BestK.ipynb 
└── UrbanPlus_Dataset.csv
```

## Technologies Used

* Python
* NumPy
* Pandas
* Scikit-learn
* Matplotlib
* Seaborn
* Jupyter Notebook
* Git & GitHub

## Installation

Clone the repository:

```bash
git clone <https://github.com/nadiaCh-dnlytix/Urban_Area-Analyzer.git>
cd Urban_Area Analyzer
```

Create and activate a virtual environment:

```bash
python -m venv urban_clustering_env
```

On Windows PowerShell:

```powershell
.\urban_clustering_env\Scripts\Activate.ps1
```

Install the required dependencies:

```bash
python -m pip install -r requirements.txt
```

## Run the Project

Run the main application:

```bash
python main.py
```

The application provides two options:

```text
1. Predict Urban Area Category
2. Exit
```

After entering the required urban-area information, the system displays the predicted cluster and category.

Example:

```text
PREDICTION RESULT

Predicted Cluster : 3
Urban Category    : Green Low-Traffic Area
```

## Future Improvements

* Improve cluster interpretation
* Add more data
* Compare different clustering algorithms
* Add more clustering evaluation metrics
* Add a graphical user interface

This project was developed as a beginner-friendly practical project to learn and implement an end-to-end unsupervised machine learning workflow.