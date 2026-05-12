from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.cluster import KMeans

def cluster_candidates(resumes):

    vectorizer = TfidfVectorizer(stop_words='english')

    X = vectorizer.fit_transform(resumes)

    model = KMeans(n_clusters=3)

    clusters = model.fit_predict(X)

    return clusters