from sentence_transformers import SentenceTransformer, util

model = SentenceTransformer('all-MiniLM-L6-v2')

sentences = ["I'm happy", "I'm full of happiness", "The cat sat on the mat"]
embeddings = model.encode(sentences)

print("Similarity (happy vs full of happiness):", util.cos_sim(embeddings[0], embeddings[1]))
print("Similarity (happy vs cat on mat):", util.cos_sim(embeddings[0], embeddings[2]))