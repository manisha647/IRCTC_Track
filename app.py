import warnings
warnings.filterwarnings("ignore", category=UserWarning)

from flask import Flask, render_template, request, jsonify  # type: ignore
import joblib  # type: ignore
import numpy as np  # type: ignore

# Initialize Flask app
app = Flask(__name__)

# Load your trained ML model
model = joblib.load("price_classifier.pkl")

# Optional: load encoders or thresholds if needed
# le = joblib.load("label_encoder.pkl")
# low_thresh, high_thresh = joblib.load("thresholds.pkl")

@app.route("/")
def home():
    return render_template("calendar.html")  # Ensure 'cal.html' is inside 'templates' folder

@app.route("/predict", methods=["POST"])
def predict():
    data = request.get_json()
    fare = data.get("fare")

    if fare is None:
        return jsonify({"error": "No fare provided"}), 400

    try:
        # Prepare input for model (wrap in array shape [1, -1])
        input_features = np.array([[fare]])  # Adjust if your model needs more features
        prediction = model.predict(input_features)[0]

        # If model returns numeric labels (0,1,2), map them to color names
        label_map = {0: "green", 1: "yellow", 2: "red"}
        predicted_label = label_map.get(prediction, str(prediction))

        return jsonify({"prediction": predicted_label})

    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    app.run(debug=True)

import random
import string
# The original PNR generation function (as provided earlier)
def generate_pnr(booking_id: int) -> str:
    ALPHABET = "ABCDEFGHJKMNPQRSTUVWXYZ23456789"
    PNR_LENGTH = 10
    ID_SEGMENT_LENGTH = 4 

    id_segment = str(booking_id).zfill(ID_SEGMENT_LENGTH)[-ID_SEGMENT_LENGTH:]
    remaining_length = PNR_LENGTH - ID_SEGMENT_LENGTH
    
    prefix_length = remaining_length // 2
    suffix_length = remaining_length - prefix_length
    
    pnr_prefix = ''.join(random.choices(ALPHABET, k=prefix_length))
    pnr_suffix = ''.join(random.choices(ALPHABET, k=suffix_length))

    final_pnr = pnr_prefix + id_segment + pnr_suffix
    return final_pnr[:PNR_LENGTH]

# --- Mocking the Database and Booking Logic ---

def process_booking(user_id, train_number):
    # 1. MOCK: Simulate saving the booking and getting the database ID (PRIMARY KEY)
    # In a real app, this would be `db.execute("INSERT INTO bookings...")`
    mock_db_new_id = random.randint(100000, 999999) 
    
    # 2. Generate the PNR
    new_pnr = generate_pnr(mock_db_new_id)
    
    # 3. MOCK: Simulate updating the PNR back to the database
    # In a real app: `db.execute("UPDATE bookings SET pnr_code = ? WHERE id = ?", (new_pnr, mock_db_new_id))`
    
    # 4. Gather all data to send to the frontend
    booking_data = {
        "pnr": new_pnr,
        "train_no": train_number,
        "journey_date": "23 Oct 2025",
        "total_fare": "₹2993"
        # ... all other details
    }
    
    return booking_data

# --- FLASK INTEGRATION EXAMPLE ---
from flask import Flask, render_template

app = Flask(__name__)

# In your app.py file

@app.route('/book', methods=['POST'])
def book_ticket():
    # ... your booking logic
    booking_info = process_booking(user_id, train_no) # type: ignore
    
    # FIX: Ensure this template name matches your HTML file and the file is in the 'templates' folder.
    return render_template('confirmation.html', booking=booking_info)

# if __name__ == '__main__':
#     app.run(debug=True)