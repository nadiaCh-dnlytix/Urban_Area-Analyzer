import pandas as pd
import numpy as np
import joblib
import matplotlib.pyplot as plt
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.decomposition import PCA

def loading_dataset(file_path='UrbanPlus_Dataset.csv'):
    return pd.read_csv(file_path)

def feature_selection(data):
    features = [
    "population_density",
    "traffic_density",
    "average_speed",
    "noise_level",
    "air_quality_index",
    "pedestrian_activity",
    "public_transport_usage",
    "commercial_activity",
    "green_space_ratio",
    "parking_pressure"
    ]
    X = data[features]
    return X

def create_pipeline(k):
    pipe  = Pipeline([
        ('imputer', SimpleImputer(strategy='median')),
        ('scaler', StandardScaler()),
        ('kmeans', KMeans(n_clusters=k, random_state=42, init='k-means++', n_init=10, max_iter=300))
    ])
    return pipe

def predict_labels(X):
    best_k = 4
    pipe = create_pipeline(best_k)
    labels = pipe.fit_predict(X)
    X_scaled = pipe[:-1].transform(X)
    centroids = X.groupby(labels)[X.columns].median()
    centroids_df = pd.DataFrame(centroids, columns=X.columns)
    centroids_df.to_csv("cluster_centroids.csv", index=True)
    # saving pipeline
    joblib.dump(pipe, 'model.pkl')
    return X_scaled, labels


def dimension_reduction(X_scaled, labels):

    pca = PCA(n_components=2, random_state=42)
    X_pca = pca.fit_transform(X_scaled)

    df_pca = pd.DataFrame(X_pca, columns=['pc1', 'pc2'])
    df_pca['clusters'] = labels

    pca_mean = df_pca.groupby('clusters')[['pc1', 'pc2']].mean()
    df_pca_mean = pd.DataFrame(pca_mean, columns=['pc1', 'pc2'])

    print('\nPca Variance Explained: ', pca.explained_variance_ratio_)
    cum_variance = np.cumsum(pca.explained_variance_ratio_)
    print('Cumulative Variance: ', cum_variance)

    # pca visualize
    plt.figure(figsize=(10,10))
    plt.scatter(df_pca['pc1'], df_pca['pc2'], c=df_pca['clusters'], s=80, marker='o')
    plt.scatter(df_pca_mean['pc1'], df_pca_mean['pc2'], s=150, marker='x')
    plt.xlabel('PC-1')
    plt.ylabel('PC-2')
    plt.title('PCA Visualization with Clusters', fontsize=30, fontweight='bold')
    plt.savefig('visualizations/clusters.png', dpi=300, bbox_inches='tight')
    plt.close()

    return X_pca

def main():
    print('='*50)
    print('\tURBAN CONDITION CLUSTERING')
    print('='*50)
    print('\nLoading Dataset.....')
    data = loading_dataset()
    print('Selecting Features.....')
    X = feature_selection(data)
    print('Predicting Labels.....')
    X_scaled, labels= predict_labels(X)
    print('Reducing Dimensions.....')
    X_pca = dimension_reduction(X_scaled, labels)
if __name__ == '__main__':
    main()


