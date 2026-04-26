import pandas as pd
import joblib

data = pd.read_csv("dataset/symptoms_dataset.csv")

# 
X = data.drop("disease", axis=1)
y = data["disease"]


symptoms = list(X.columns)
joblib.dump(symptoms, "symptoms_list.pkl")


from sklearn.ensemble import RandomForestClassifier
model = RandomForestClassifier()
model.fit(X, y)


joblib.dump(model, "disease_model.pkl")

print("Model + symptoms list saved successfully")