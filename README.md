# Text Clustering Project

This project implements a machine learning pipeline to categorize 2,500+ Korean conversational sentences using **TF-IDF vectorization** and **K-Means clustering**. It focuses on automating the organization of unstructured text data into semantically consistent thematic clusters.

## 🚀 Key Features
- **Semantic Grouping:** Categorizes unstructured text into 17 distinct thematic clusters based on high-dimensional lexical similarity.
- **Model Convergence:** Optimizes feature space consistency using L2 normalization, achieving near-zero intra-cluster centroid distances ($\approx 10^{-8}$).
- **Dataset Refinement:** Produces a structured output to facilitate efficient corpus exploration, manual review, and high-quality data curation.

## 🛠 Tech Stack
- **Language:** Python
- **Libraries:** - `Pandas`: For data manipulation and Excel I/O.
    - `Scikit-learn`: For TF-IDF vectorization, K-Means clustering, and data normalization.

## 📊 Methodology
1. **Vectorization:** Computes term importance using TF-IDF and applies L2 normalization to ensure uniform feature scaling.
2. **Clustering:** Applies K-Means algorithm ($k = 17$) to group sentences by semantic similarity.
3. **Evaluation:** Calculates intra-cluster centroid distances to validate model cohesion, ensure strong convergence, and identify outliers.

## 📈 Results
- Automated labeling of 2,500+ conversational sentences into 17 thematic categories.
- Achieved high model convergence with intra-cluster distances at a magnitude of $10^{-8}$, demonstrating strong semantic consistency within each cluster.
