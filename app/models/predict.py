import joblib
import numpy as np
import pandas as pd

def predict_next_days(model_path = "app/models/model.pkl", n_days=7):
    model = joblib.load(model_path)

    # future days : assuming last index was X=9 --> next 7: 10 - 16

    future_days = np.array([[i] for i in range(10, 10 + n_days)])
    predictions = model.predict(future_days)

    results = pd.DataFrame(
        {
            "Day" : [f"Day {i+1}" for i in range(n_days)],
            "predicted sales" : [round(p, 2) for p in predictions]
        }
    )
    
    return results

