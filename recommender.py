import pickle
from sklearn.metrics.pairwise import linear_kernel

movies = pickle.load(open("movie_list.pkl","rb"))
tfidf_matrix = pickle.load(open("tfidf_matrix.pkl","rb"))
indices = pickle.load(open("indices.pkl","rb"))

cosine_sim = linear_kernel(tfidf_matrix, tfidf_matrix)

def recommend(movie):

    idx = indices[movie]

    sim_scores = list(enumerate(cosine_sim[idx]))

    sim_scores = sorted(sim_scores,key=lambda x:x[1],reverse=True)

    sim_scores = sim_scores[1:6]

    movie_indices = [i[0] for i in sim_scores]

    return movies.iloc[movie_indices]["title"].tolist()