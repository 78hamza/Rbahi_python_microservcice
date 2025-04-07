import pandas as pd
from sklearn.linear_model import LinearRegression
import joblib
import os

def train_sales_model(csv_path="app/data/sales.csv", model_path="app/model/model.pkl"):
    # load dataset
    df = pd.read_csv(csv_path)

    # convert dates to numeric 
    df = df.reset_index()
    df['day'] = df.index # simple feature

    X = df[['day']]
    y = df['total_sales']

    # train model 
    model = LinearRegression()
    model.fit(X,y)

    # save the model
    joblib.dump(model, model_path)
    print(f"Model trained and saved successfully to the {model_path}")


if __name__ == "__main__":
    train_sales_model()


# this will 
    # read sales.csv file 
    # train a simpel linear regression model 
    # save it to model.pkl