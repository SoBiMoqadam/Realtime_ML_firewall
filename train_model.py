
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import pickle, os

# Create a tiny synthetic dataset
# features: len, proto, sport, dport, flags
rng = np.random.RandomState(42)
n_benign = 500
n_mal = 200

benign = np.column_stack([
    rng.randint(40,1500,size=n_benign),  # len
    rng.choice([6,17], size=n_benign, p=[0.8,0.2]), # proto TCP/UDP
    rng.randint(1024,65535,size=n_benign), # sport
    rng.choice([80,443,53,22,123], size=n_benign, p=[0.25,0.25,0.15,0.1,0.25]), # dport
    rng.randint(0,64,size=n_benign) # flags
])
mal = np.column_stack([
    rng.randint(40,1500,size=n_mal),
    rng.choice([6,17], size=n_mal, p=[0.9,0.1]),
    rng.randint(1024,65535,size=n_mal),
    rng.choice([4444,5555,6666,22], size=n_mal, p=[0.4,0.2,0.2,0.2]),
    rng.randint(0,64,size=n_mal)
])
X = np.vstack([benign, mal])
y = np.hstack([np.zeros(n_benign), np.ones(n_mal)])

clf = RandomForestClassifier(n_estimators=50, random_state=1)
clf.fit(X,y)

MODEL_PATH = os.path.join(os.path.dirname(__file__), "model.pkl")
pickle.dump(clf, open(MODEL_PATH, "wb"))
print("Trained and saved model to", MODEL_PATH)
