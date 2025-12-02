import numpy as np
from sentence_transformers import SentenceTransformer

def build_embeddings(texts, model_name="sentence-transformers/all-mpnet-base-v2", batch_size=64):
    model = SentenceTransformer(model_name)
    embeddings = model.encode(
        texts,
        batch_size=batch_size,
        convert_to_numpy=True,
        normalize_embeddings=True,
        show_progress_bar=True
    )
    return embeddings
