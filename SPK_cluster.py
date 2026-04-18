import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.cluster import KMeans
from sklearn.preprocessing import normalize

# Load data
file_path = '/Users/jeongtaehee/Library/CloudStorage/OneDrive-Personal/문서/SPK_corpus.xlsx'
df = pd.read_excel(file_path)

# Vectorize text
vec = TfidfVectorizer()
tfidf_data = vec.fit_transform(df['Source_Korean'].astype(str))
tfidf_normalized = normalize(tfidf_data)

# K-Means
n_clusters = 10
km = KMeans(n_clusters=n_clusters, random_state=42, n_init=10)
km.fit(tfidf_data)

# Cluster and Distance
df['Cluster'] = km.labels_
distances = km.transform(tfidf_normalized)
df['Distance'] = [distances[i, cluster] for i, cluster in enumerate(km.labels_)]

# Save result
df.to_excel('/Users/jeongtaehee/Desktop/IB/SPK 인턴/Clustered_Result.xlsx', index=False)
print("Clustering complete.")
