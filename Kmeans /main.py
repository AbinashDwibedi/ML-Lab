import pandas as pd
from sklearn.cluster import KMeans
import matplotlib.pyplot as plt
import numpy as np

data = pd.read_csv("./Mall_Customers.csv")

X = data[['Annual Income (k$)', 'Spending Score (1-100)', 'Age']]


kmeans = KMeans(n_clusters=3, random_state=42)
kmeans.fit(X)
data['Cluster'] = kmeans.labels_

plt.figure(figsize=(8, 6))

for i in range(3):
    cluster = data[data['Cluster'] == i]
    plt.scatter(cluster['Annual Income (k$)'], cluster['Spending Score (1-100)'], label=f'Cluster {i+1}')

# Plot centroids
plt.scatter(kmeans.cluster_centers_[:, 0], kmeans.cluster_centers_[:, 1],
            s=250, c='black', marker='X', label='Centroids')

plt.title('Customer Segmentation using K-Means')
plt.xlabel('Annual Income (k$)')
plt.ylabel('Spending Score (1-100)')
plt.legend()
plt.show()

