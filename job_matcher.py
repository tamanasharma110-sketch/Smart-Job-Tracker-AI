from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def match_jobs(resume_text, job_list):
    documents = [resume_text] + job_list

    tfidf = TfidfVectorizer().fit_transform(documents)
    similarity = cosine_similarity(tfidf[0:1], tfidf[1:]).flatten()

    results = list(zip(job_list, similarity))
    results.sort(key=lambda x: x[1], reverse=True)

    return results