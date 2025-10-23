import pandas as pd
df= pd.read_csv('car_data.csv')
df.head()
df['Selling_Price']= df['Selling_Price']*100000
df['Present_Price']= df['Present_Price']*100000
df.head()
import datetime
#create the year object of current date
current_year= datetime.date.today().year
print(current_year)
df['Car_Age']= current_year-df['Year']
df.head()
df= pd.get_dummies(df.drop(columns=['Car_Name','Seller_Type'],axis=1),dtype= int)
df.head()
df.to_csv('car_cleaned_data.csv')