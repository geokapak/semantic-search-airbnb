import faiss
import numpy as np

def build_faiss_index(embeddings, save_path):
    dimension = embeddings.shape[1]
    index = faiss.IndexFlatIP(dimension)
    index.add(embeddings)
    faiss.write_index(index, save_path)
    return index
