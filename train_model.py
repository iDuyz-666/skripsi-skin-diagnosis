import pandas as pd
from sklearn.naive_bayes import MultinomialNB
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
import joblib

FEATURE_NAMES = [
    "gatal_malam","ruam","bintik_merah","garis_tipis",
    "kulit_bersisik","infeksi_garukan","lokasi_sela_jari","penularan_keluarga"
]

df = pd.read_csv("data_skabies.csv")

# validasi
for f in FEATURE_NAMES + ["skabies"]:
    if f not in df.columns:
        raise ValueError(f"Kolom '{f}' tidak ditemukan di CSV.")

X = df[FEATURE_NAMES]
y = df["skabies"]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)

model = MultinomialNB()
model.fit(X_train, y_train)

joblib.dump(model, "naive_bayes_model.pkl")
print("✅ Model disimpan: naive_bayes_model.pkl")

y_pred = model.predict(X_test)
print("Akurasi test:", accuracy_score(y_test, y_pred))
print("Classification Report:\n", classification_report(y_test, y_pred))
print("Confusion Matrix:\n", confusion_matrix(y_test, y_pred))
