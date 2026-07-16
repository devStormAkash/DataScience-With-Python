import os 
import joblib

import numpy as np
import pandas as pd

from sklearn.model_selection import StratifiedShuffleSplit
from sklearn.impute import SimpleImputer
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LinearRegression
from sklearn.tree import DecisionTreeRegressor
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import root_mean_squared_error
from sklearn.model_selection import cross_val_score

MODEL_FILE = 'model.pkl'
PIPELINE_FILE = 'pipeline.pkl'

def build_pipeline(num_attribs,cat_attribs): 
    # Build pipeline for numerical and categorical 
    num_pipe = Pipeline([
        ("impute",SimpleImputer(strategy="median")),
        ("scale",StandardScaler())
    ])

    cat_pipe = Pipeline([
        ("encode",OneHotEncoder(handle_unknown='ignore'))
    ])

    # Build full pipeline
    full_pipeline = ColumnTransformer([
        ("num",num_pipe,num_attribs),
        ("cat",cat_pipe,cat_attribs)
    ])

    return full_pipeline



if not os.path.exists(MODEL_FILE): 
    # Train the model
    housing = pd.read_csv(r"housing.csv")
    housing["median_income_cat"] = pd.cut(housing["median_income"],bins=[0.0,1.5,3,4.5,6,np.inf],labels=[1,2,3,4,5])

    # Stratified shuffle split 
    ss = StratifiedShuffleSplit(n_splits=1,test_size=0.2,random_state=42)
    for train_index,test_index in ss.split(housing,housing["median_income_cat"]):
        strat_train_set = housing.loc[train_index].drop("median_income_cat",axis=1).copy()
        strat_test_set = housing.loc[test_index].drop("median_income_cat",axis=1).copy()
        strat_test_set.to_csv("input.csv",index=False)

    housing = strat_train_set.copy()    
    housing_labels = housing["median_house_value"].copy()
    housing_features = housing.drop("median_house_value",axis=1).copy()

    num_attribs = housing_features.drop("ocean_proximity",axis=1).columns.tolist()
    cat_attribs = ["ocean_proximity"]

    # Build the pipeline 
    pipeline = build_pipeline(num_attribs,cat_attribs)
    housing_prepared = pipeline.fit_transform(housing_features)
    # print(housing_prepared)
    # Fit data in random forest 
    model = RandomForestRegressor(random_state=42)
    model.fit(housing_prepared,housing_labels)

    # Dump the model and pipeline in the pickle for the first time only
    joblib.dump(model,MODEL_FILE)
    joblib.dump(pipeline,PIPELINE_FILE)
    print("Model Trained Succesfully!!")
else:
    # Do the prediction or inference of the input 
    model = joblib.load(MODEL_FILE)
    pipeline = joblib.load(PIPELINE_FILE)
    input_data = pd.read_csv(r"input.csv")
    actual_price = input_data["median_house_value"]
    X_input = input_data.drop("median_house_value",axis=1).copy()
    input_data_transform = pipeline.transform(X_input)
    prediction = model.predict(input_data_transform)
    input_data["Predicted_price"] = prediction
    input_data["Actual Price"] = actual_price
    input_data.to_csv("output.csv",index=False)
    print("Inference completed.Result saved in output")
