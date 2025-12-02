import faiss
import pandas as pd
from sentence_transformers import SentenceTransformer

class SemanticSearchEngine:
    def __init__(self, index_path, df_path, model_name="sentence-transformers/all-mpnet-base-v2"):
        print("Loading FAISS index...")
        self.index = faiss.read_index(index_path)

        print("Loading dataframe...")
        self.df = pd.read_parquet(df_path)

        print("Loading model...")
        self.model = SentenceTransformer(model_name)

        print("Ready to search!")

    def search(self, query, k=5):
        emb = self.model.encode([query], normalize_embeddings=True)
        emb = emb.reshape(1, -1)

        scores, idx = self.index.search(emb, k)

        results = []
        for rank, i in enumerate(idx[0]):
            results.append({
                "rank": rank + 1,
                "review": self.df.iloc[i]["cleaned_text"]
            })

        return results
