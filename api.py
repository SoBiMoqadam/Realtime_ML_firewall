
from fastapi import FastAPI
import pickle, os
app = FastAPI()
MODEL_PATH = os.path.join(os.path.dirname(__file__), "model.pkl")
@app.get("/health")
def health():
    return {"status":"ok"}

@app.get("/model")
def model_info():
    try:
        clf = pickle.load(open(MODEL_PATH,"rb"))
        return {"model":"loaded","type":type(clf).__name__}
    except Exception:
        return {"model":"none"}
