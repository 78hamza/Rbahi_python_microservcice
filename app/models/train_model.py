import pandas as pd
from sklearn.linear_model import LinearRegression
import joblib
import os

def train_sales_model(file_path ="app/data/sales", model_path = "app/models/model.pkl"):
    # load dataset 
    try:
        if file_path.endswith('.xlsx'):
            df = pd.read_excel(file_path)
            print("Read excel file (.xlsx)")
        else:
            try:
                df = pd.read_csv(file_path, encoding="utf-8")
                print("read csv file with UTF-8 encoding")
            except UnicodeEncodeError:
                df = pd.read_csv(file_path, encoding="ISO-8859-1")
                print("Fall back to ISO-8859-1 encoding for csv")
    except Exception as e:
        print(f"Error reading file {e}")
        return 
    
    # handld datetiem format
    df['date'] = pd.to_datetime(df['date'])
    df = df.sort_values(by='date').reset_index(drop=True)
    df['date'] = range(len(df)) # proper numericd featreu from sorte ddate

    # train model 
    X = df[['date']]
    y = df['total_sales']

    model = LinearRegression()
    model.fit(X, y)

    # make sure mode directory exiss
    os.makedirs(os.path.dirname(model_path), exist_ok=True)
    
    # save the model 
    joblib.dump(model, model_path)
    print(f"model trained and saved successfully ot {model_path}")


if __name__ == "__main__":
    train_sales_model()