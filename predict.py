import joblib
import numpy as np

model = joblib.load("disease_model.pkl")

# fever, cough, headache, fatigue, nausea
symptoms = np.array([[1, 0, 1, 1, 0]])

prediction = model.predict(symptoms)

print("Predicted Disease:", prediction[0])