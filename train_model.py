import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import joblib

data = pd.read_csv("dataset/resistance_training.csv")

X = data[["genome_length","gc_content"]]
y = data["label"]

model = RandomForestClassifier()
model.fit(X,y)

joblib.dump(model,"models/resistance_model.pkl")

print("Model trained successfully")