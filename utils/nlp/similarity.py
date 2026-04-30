from sentence_transformers import SentenceTransformer, util
from config.settings import SIMILARITY_MODEL

model = SentenceTransformer(SIMILARITY_MODEL)


def find_similar(query, corpus):
    query_emb = model.encode(query, convert_to_tensor=True)
    corpus_emb = model.encode(corpus, convert_to_tensor=True)

    scores = util.cos_sim(query_emb, corpus_emb)[0]
    top = scores.topk(2)

    return [
        corpus[idx] for idx in top[1]
    ]