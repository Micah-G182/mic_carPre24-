import pandas as pd
df = pd.read_csv('car_cleaned_data.csv')
df.head()

X = df[['Present_Price','Kms_Driven','Car_Age','Fuel_Type_CNG','Fuel_Type_Diesel','Fuel_Type_Petrol','Transmission_Automatic','Transmission_Manual']]
y = df['Selling_Price']
#fitting simple linear regression to the training
from sklearn.ensemble import RandomForestRegressor
model = RandomForestRegressor()
model.fit(X,y)
#store the model in a pickle file. joblib can also be used but has to be installed
import pickle
with open('Rfr_model.pkl','wb') as model_file:
    pickle.dump(model,model_file)
