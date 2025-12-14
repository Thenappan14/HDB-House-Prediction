import streamlit as st
import joblib

# Display logo and title
st.image("hdb.png", width=200)  # Adjust width if needed
st.title("HDB Resale Price Prediction")

# User input fields
st.header("Enter House Details")

# Postal code input
postal_code = st.text_input("Postal Code:", "Enter postal code")

# CBD Distance slider
cbd_dist = st.slider("CBD Distance (meters):", min_value=0, max_value=5000, step=50, value=2000)

# Closest MRT Distance slider
closest_mrt_dist = st.slider("Closest MRT Distance (meters):", min_value=0, max_value=2000, step=10, value=500)

# Sale month (date input)
sale_month = st.date_input("Sale Month:")

# Storey range (dropdown)
storey_range_mapping = {
    "1 to 5": 1.5,
    "6 to 10": 6.5,
    "10 to 15": 10.5,
    "15 to 20": 15.5,
    "Above 20": 20.5
}

storey_range_display = st.selectbox(
    "Storey Range:",
    list(storey_range_mapping.keys())  # Display the keys as dropdown options
)

# Get the corresponding numerical value
storey_range_value = storey_range_mapping[storey_range_display]

# Floor area (sqm)
floor_area_sqm = st.number_input("Floor Area (sqm):", min_value=10.0, max_value=200.0, step=1.0, value=100.0)

# Remaining lease (years)
remaining_lease = st.slider("Remaining Lease (years):", min_value=1, max_value=99, step=1, value=70)

# House type (dropdown)
house_type = st.selectbox(
    "House Type:",
    ["2 ROOM", "3 ROOM", "4 ROOM", "5 ROOM", "EXECUTIVE", "MULTI-GENERATION"]
)

# Convert house type to boolean flags
flat_type_flags = {
    "flat_type_2 ROOM": house_type == "2 ROOM",
    "flat_type_3 ROOM": house_type == "3 ROOM",
    "flat_type_4 ROOM": house_type == "4 ROOM",
    "flat_type_5 ROOM": house_type == "5 ROOM",
    "flat_type_EXECUTIVE": house_type == "EXECUTIVE",
    "flat_type_MULTI-GENERATION": house_type == "MULTI-GENERATION"
}

# Show user inputs
st.subheader("User Inputs:")
st.write("Postal Code:", postal_code)
st.write("CBD Distance (meters):", cbd_dist)
st.write("Closest MRT Distance (meters):", closest_mrt_dist)
st.write("Sale Month:", sale_month)
st.write("Storey Range (numerical):", storey_range_value)
st.write("Floor Area (sqm):", floor_area_sqm)
st.write("Remaining Lease (years):", remaining_lease)
st.write("House Type:", house_type)

# Add a button for prediction
if st.button("Predict Resale Price"):
    # Ensure postal_code is converted to numeric if required by the model
    try:
        postal_code_numeric = float(postal_code)
    except ValueError:
        st.error("Postal Code must be a valid number.")
        postal_code_numeric = 0  # Default value if input is invalid

    # Construct the input list for the model
    house_to_value = [
        postal_code_numeric,           # postal_code
        closest_mrt_dist,              # closest_mrt_dist
        cbd_dist,                      # cbd_dist
        sale_month.strftime("%Y.%m"),  # sale_month in YYYY.MM format
        storey_range_value,            # storey_range (numerical)
        floor_area_sqm,                # floor_area_sqm
        remaining_lease,               # remaining_lease
        flat_type_flags["flat_type_2 ROOM"],  # flat_type_2 ROOM
        flat_type_flags["flat_type_3 ROOM"],  # flat_type_3 ROOM
        flat_type_flags["flat_type_4 ROOM"],  # flat_type_4 ROOM
        flat_type_flags["flat_type_5 ROOM"],  # flat_type_5 ROOM
        flat_type_flags["flat_type_EXECUTIVE"],  # flat_type_EXECUTIVE
        flat_type_flags["flat_type_MULTI-GENERATION"]  # flat_type_MULTI-GENERATION
    ]

    # Load your trained model
    try:
        GBR = joblib.load('trained_model.pkl')  # Ensure this file exists in the directory

        # Make a prediction using the model
        predicted_home_values = GBR.predict([house_to_value])
        predicted_price = predicted_home_values[0]

        # Display the predicted price
        st.success(f"Predicted Resale Price: ${predicted_price:,.2f}")
    except FileNotFoundError:
        st.error("Model file 'trained_model.pkl' not found. Please ensure the file is in the correct directory.")
    except Exception as e:
        st.error(f"An error occurred while making the prediction: {e}")
