import streamlit as st
import numpy as np
import pickle
#css styling
st.markdown("""
<style>
       .block-container {
            border: 10px solid rgba(0,250,0,1.0)
            border-style: double;
            padding: 20px 10px
            border-radius: 10px}
        body{
            background-color: rgba(0,0,150,0.3);
            padding: 20px 10px;
            }
        p {
            color: maroon;
            }
        h1 {
            color: darkgreen:
            }
</style>
""",unsafe_allow_html=True)
#load trained random forest regression model
model = pickle.load(open('Rfr_model.pkl','rb'))
#streamlit UI
st.set_page_config(page_title="Micy Used Car Price Predictor",layout='centered')
st.title("MGN Used Car Price Prediction")
st.markdown("Enter the details of the car below to predict the price.")
# input fields
kms = st.number_input("Kilometers Driven",min_value=0,max_value=300000,step=1000)
age = st.number_input("Age of the Car(in years)",min_value=0,max_value=25,step=1)
oprice = st.number_input("Original Price(Rs.)",min_value=500000,max_value=5000000,step=10000)
fuel_type= st.selectbox("Fuel Type",["CNG","Diesel","Petrol","Other"])
transmission = st.radio("Transmission",["Manual","Automatic"])
# condition
if fuel_type == 'Petrol':
    fuel = [0.0,0.0,1.0]
elif fuel_type == 'Diesel':
    fuel = [0.0,1.0,0.0]
elif fuel_type == 'CNG':
    fuel = [1.0,0.0,0.0]
else:
    fuel = [0.0,0.0,0.0] #in case of other
if transmission == 'Automatic':
    transmission_vals = [1.0,0.0]
else:
    transmission_vals = [0.0,1.0]

#predict
if st.button("Predict Price"):
    data = np.array([[oprice,kms,age,fuel[0],fuel[1],fuel[2],transmission_vals[0],transmission_vals[1]]])
    result = np.round(model.predict(data))
    st.success(f"Predicted Car Price:Rps.{result[0]:,.0f}")

