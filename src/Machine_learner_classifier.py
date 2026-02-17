
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
import joblib

def train_model(X, y):
    model = RandomForestClassifier(n_estimators=100)
    model.fit(X, y)
    joblib.dump(model, "models/ponzi_classifier.pkl")
    return model
def load_model():
    return joblib.load("models/ponzi_classifier.pkl")
def predict(model, value):
    return model.predict([[value]])[0]