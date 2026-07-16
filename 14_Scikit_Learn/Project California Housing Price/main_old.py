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

# 1. Read the housing data
housing = pd.read_csv(r"housing.csv")

# 2. Now add median income category to the housing data accoeding to median_income
housing['median_income_cat'] = pd.cut(housing['median_income'],bins=[0,1.5,3,4.5,6,np.inf],labels=[1,2,3,4,5])
# print(housing.head())

# 3. Now split the data according to median income category
ss = StratifiedShuffleSplit(n_splits=1,test_size=0.2,random_state=42)
for train_index,test_index in ss.split(housing,housing['median_income_cat']):
    strat_train_set = housing.loc[train_index].drop('median_income_cat',axis=1)
    strat_test_set = housing.loc[test_index].drop('median_income_cat',axis=1)

# print(strat_train_set)
# print(strat_test_set)

# We will work with copy of strat_train_set
housing = strat_train_set.copy()

# 4. Seperate features and labels
housing_features = housing.drop('median_house_value',axis=1).copy()
housing_labels = housing['median_house_value'].copy()
# print(housing_features)
# print(housing_labels)

# 5. seperate the numerical and categorical columns
num_attribs = housing_features.drop('ocean_proximity',axis=1).columns.tolist()
cat_attribs = ["ocean_proximity"]

# 6. Build pipeline for numerical and categorical 
num_pipe = Pipeline([
    ("impute",SimpleImputer(strategy="median")),
    ("scale",StandardScaler())
])

cat_pipe = Pipeline([
    ("encode",OneHotEncoder(handle_unknown='ignore'))
])

# 7. Build full pipeline
full_pipeline = ColumnTransformer([
    ("num",num_pipe,num_attribs),
    ("cat",cat_pipe,cat_attribs)
])

housing_prepared = full_pipeline.fit_transform(housing_features)
# housing_prepared = pd.DataFrame(housing_prepared,columns=housing_features.columns,index=housing_features.index)
# print(housing_prepared)


""" # 8. Apply the linear regression model
lin_reg = LinearRegression()
lin_reg.fit(housing_prepared,housing_labels)
lin_pred = lin_reg.predict(housing_prepared)
lin_rmse = root_mean_squared_error(housing_labels,lin_pred)
print(f'RMSE Error in Linear Regression {lin_rmse}')

# 9. Apply the decision tree model
dec_reg = DecisionTreeRegressor()
dec_reg.fit(housing_prepared,housing_labels)
dec_pred = dec_reg.predict(housing_prepared)
dec_rmse = root_mean_squared_error(housing_labels,dec_pred)
print(f'RMSE Error in DecisionTreeRegressor {dec_rmse}')


# 10. Apply the decision tree model
rForest_reg = RandomForestRegressor()
rForest_reg.fit(housing_prepared,housing_labels)
rForest_pred = rForest_reg.predict(housing_prepared)
rForest_rmse = root_mean_squared_error(housing_labels, rForest_pred)
print(f'RMSE Error in DecisionTreeRegressor {rForest_rmse}')
 """


# 8. Apply the linear regression model
lin_reg = LinearRegression()
lin_cross_val = -cross_val_score(lin_reg,housing_prepared,housing_labels,cv=10,scoring='neg_root_mean_squared_error')
print(f'RMSE Error in Linear Regression {lin_cross_val.mean()}')

# 9. Apply the decision tree model
dec_reg = DecisionTreeRegressor()
dec_cross_val = -cross_val_score(dec_reg,housing_prepared,housing_labels,cv=10,scoring='neg_root_mean_squared_error')
print(f'RMSE Error in DecisionTreeRegressor {dec_cross_val.mean()}')


# 10. Apply the decision tree model
rForest_reg = RandomForestRegressor()
rForest_cross_val = -cross_val_score(rForest_reg,housing_prepared,housing_labels,cv=10,scoring='neg_root_mean_squared_error')
print(f'RMSE Error in DecisionTreeRegressor {rForest_cross_val.mean()}')


