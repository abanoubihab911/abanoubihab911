def find_file(name):
    for root, _, files in os.walk("/kaggle/input"):
        if name in files:
            return os.path.join(root, name)
    return None

df1 = pd.read_csv(find_file("Symptom2Disease.csv"))
df2 = pd.read_csv(find_file("Training.csv"))

df1 = df1[['text','label']]
df1.columns = ['symptoms','disease']

symptom_cols = df2.columns[:-1]

def convert(row):
    return " ".join([c for c in symptom_cols if row[c]==1])

df2['symptoms'] = df2.apply(convert, axis=1)
df2 = df2[['symptoms','prognosis']]
df2.columns = ['symptoms','disease']

df = pd.concat([df1,df2]).dropna()

# تقليل الحجم (عشان السرعة)
df = df.sample(3000, random_state=42)

import os
import numpy as np
import pickle

# =========================
# ⚡ تأكد إن الداتا واحدة
# =========================
df = df.sample(3000, random_state=42).reset_index(drop=True)

texts = df['symptoms'].tolist()
labels = df['disease'].tolist()


# =========================
# ⚡ BATCH EMBEDDING
# =========================
def embed_batch(texts):
    inputs = tokenizer(
        texts,
        return_tensors="pt",
        padding=True,
        truncation=True,
        max_length=128
    )

    with torch.no_grad():
        outputs = bert_model(**inputs)

    return outputs.last_hidden_state.mean(dim=1).numpy()


# =========================
# 💾 CACHE FIXED (linked to df size)
# =========================
cache_file = f"bert_embeddings_{len(df)}.pkl"

if os.path.exists(cache_file):
    print("⚡ Loading cached embeddings...")
    X = pickle.load(open(cache_file, "rb"))

else:
    print("🚀 Computing embeddings...")

    batch_size = 16
    X_list = []

    for i in range(0, len(texts), batch_size):
        batch = texts[i:i+batch_size]
        X_list.append(embed_batch(batch))

        if i % 200 == 0:
            print(f"Processed {i}/{len(texts)}")

    X = np.vstack(X_list)

    print("💾 Saving cache...")
    pickle.dump(X, open(cache_file, "wb"))


# =========================
# 🧪 TRAIN (FIXED ALIGNMENT)
# =========================
print("🧠 Training model...")

model = LogisticRegression(max_iter=1000)
model.fit(X, labels)

print("✅ Training complete")