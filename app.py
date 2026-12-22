from flask import Flask, render_template, request
import math

app = Flask(__name__)

# --- SETTINGS YOU CAN CHANGE ---
CLASS_LAT = 5.6037  # GCTU Tesano - change this after testing
CLASS_LNG = -0.2236
ALLOWED_RADIUS = 200  # meters - big enough for indoor GPS
TEST_MODE = True  # True = allows check-in from laptop for testing. Change to False for real class
# -------------------------------

def distance_meters(lat1, lng1, lat2, lng2):
    R = 6371000
    p1 = math.radians(lat1); p2 = math.radians(lat2)
    dphi = math.radians(lat2 - lat1)
    dlmb = math.radians(lng2 - lng1)
    a = math.sin(dphi/2)**2 + math.cos(p1)*math.cos(p2)*math.sin(dlmb/2)**2
    return 2 * R * math.asin(math.sqrt(a))

@app.route("/")
def home():
    return render_template("checkin.html", test_mode=TEST_MODE)

@app.route("/checkin", methods=["POST"])
def checkin():
    index_no = request.form.get("index_no")
    lat = float(request.form.get("lat") or 0)
    lng = float(request.form.get("lng") or 0)
    dist = distance_meters(lat, lng, CLASS_LAT, CLASS_LNG)

    if TEST_MODE or dist <= ALLOWED_RADIUS:
        return f"✅ {index_no} marked present! Distance: {round(dist)}m"
    else:
        return f"❌ You are not in the classroom. Distance: {round(dist)}m from class. You need to be within {ALLOWED_RADIUS}m"

if __name__ == "__main__":
    app.run(debug=True)
