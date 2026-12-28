import streamlit as st
import pandas as pd
import joblib

# Load the trained model and feature columns
model = joblib.load("models/random_forest_model.pkl")
feature_columns = joblib.load("models/feature_columns.pkl")

# Page configuration
st.set_page_config(
    page_title="Airline Satisfaction Prediction",
    page_icon="✈️",
    layout="wide"
)

st.title("✈️ Airline Passenger Satisfaction Prediction")
st.write("Enter passenger information to predict satisfaction.")

# Passenger information
st.header("Passenger Information")

col1, col2 = st.columns(2)

with col1:
    age = st.number_input("Age", min_value=7, max_value=100, value=30)
    flight_distance = st.number_input("Flight Distance", min_value=0, value=1000)
    wifi = st.selectbox("Inflight WiFi Service", [0, 1, 2, 3, 4, 5])
    departure_convenient = st.selectbox("Departure/Arrival Time Convenient", [0, 1, 2, 3, 4, 5])
    online_booking = st.selectbox("Ease of Online Booking", [0, 1, 2, 3, 4, 5])
    gate_location = st.selectbox("Gate Location", [0, 1, 2, 3, 4, 5])
    food = st.selectbox("Food and Drink", [0, 1, 2, 3, 4, 5])
    online_boarding = st.selectbox("Online Boarding", [0, 1, 2, 3, 4, 5])
    seat_comfort = st.selectbox("Seat Comfort", [0, 1, 2, 3, 4, 5])
    entertainment = st.selectbox("Inflight Entertainment", [0, 1, 2, 3, 4, 5])
    onboard_service = st.selectbox("On-board Service", [0, 1, 2, 3, 4, 5])

with col2:
    legroom = st.selectbox("Leg Room Service", [0, 1, 2, 3, 4, 5])
    baggage = st.selectbox("Baggage Handling", [0, 1, 2, 3, 4, 5])
    checkin = st.selectbox("Check-in Service", [0, 1, 2, 3, 4, 5])
    cleanliness = st.selectbox("Cleanliness", [0, 1, 2, 3, 4, 5])
    departure_delay = st.number_input("Departure Delay (Minutes)", min_value=0, value=0)
    arrival_delay = st.number_input("Arrival Delay (Minutes)", min_value=0, value=0)

    gender = st.selectbox("Gender", ["Male", "Female"])
    customer_type = st.selectbox("Customer Type", ["Loyal Customer", "disloyal Customer"])
    travel_type = st.selectbox("Type of Travel", ["Business travel", "Personal Travel"])
    travel_class = st.selectbox("Class", ["Business", "Eco", "Eco Plus"])

# Prepare input data
input_data = pd.DataFrame([{
    "Age": age,
    "Flight Distance": flight_distance,
    "Inflight wifi service": wifi,
    "Departure/Arrival time convenient": departure_convenient,
    "Ease of Online booking": online_booking,
    "Gate location": gate_location,
    "Food and drink": food,
    "Online boarding": online_boarding,
    "Seat comfort": seat_comfort,
    "Inflight entertainment": entertainment,
    "On-board service": onboard_service,
    "Leg room service": legroom,
    "Baggage handling": baggage,
    "Checkin service": checkin,
    "Cleanliness": cleanliness,
    "Departure Delay in Minutes": departure_delay,
    "Arrival Delay in Minutes": arrival_delay,
    "Gender_Male": 1 if gender == "Male" else 0,
    "Customer Type_disloyal Customer": 1 if customer_type == "disloyal Customer" else 0,
    "Type of Travel_Personal Travel": 1 if travel_type == "Personal Travel" else 0,
    "Class_Eco": 1 if travel_class == "Eco" else 0,
    "Class_Eco Plus": 1 if travel_class == "Eco Plus" else 0
}])

# Match the training feature order
input_data = input_data.reindex(columns=feature_columns, fill_value=0)


# Prediction button
if st.button("Predict Satisfaction"):
    prediction = model.predict(input_data)[0]

    st.subheader("Prediction Result")

    if prediction == 1:
        st.success("The passenger is likely to be SATISFIED! 😊")
    else:
        st.error("The passenger is likely to be DISSATISFIED. 😞")

    # Feature Importance Graph
    st.subheader("Top 10 Important Features")

    importance = pd.DataFrame({
        "Feature": feature_columns,
        "Importance": model.feature_importances_
    })

    importance = importance.sort_values(
        by="Importance", ascending=False
    ).head(10)

    st.bar_chart(
        importance.set_index("Feature")
    )
