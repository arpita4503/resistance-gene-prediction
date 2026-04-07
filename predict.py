import joblib
import pandas as pd

model = joblib.load("models/resistance_model.pkl")

def predict_resistance(genome_length,gc_content):

    X = pd.DataFrame([[genome_length,gc_content]],
                     columns=["genome_length","gc_content"])

    result = model.predict(X)

    if result[0]==1:
        return "Resistant"
    else:
        return "Sensitive"