from flask import Flask, render_template, jsonify, request
import os
import cv2
import numpy as np
from werkzeug.utils import secure_filename

app = Flask(__name__)
app.config["UPLOAD_FOLDER"] = "uploads"
os.makedirs("uploads", exist_ok=True)

# LOCURI DE PARCARE (aranjate pe linii ca în hartă)
parking_spots = [

    # UNIVERSITATE (controlat de video)
    {"id": 1, "zone": "Universitate", "lat": 45.904760, "lng": 28.197716,
     "status": "free", "roi": [100,200,120,80], "controlled_by_video": True},


{"id": 2, "zone": "Universitate", "lat": 45.904838, "lng": 28.197688, "status": "free"},
{"id": 3, "zone": "Universitate", "lat": 45.904917, "lng": 28.197660, "status": "occupied"},
{"id": 4, "zone": "Universitate", "lat": 45.904995, "lng": 28.197633, "status": "free"},
{"id": 5, "zone": "Universitate", "lat": 45.905074, "lng": 28.197605, "status": "occupied"},
{"id": 6, "zone": "Universitate", "lat": 45.905152, "lng": 28.197577, "status": "occupied"},
{"id": 7, "zone": "Universitate", "lat": 45.905231, "lng": 28.197549, "status": "free"},
{"id": 8, "zone": "Universitate", "lat": 45.905309, "lng": 28.197522, "status": "free"},
{"id": 9, "zone": "Universitate", "lat": 45.905388, "lng": 28.197494, "status": "occupied"},
{"id": 10, "zone": "Universitate", "lat": 45.905466, "lng": 28.197467, "status": "free"},
{"id": 11, "zone": "Universitate", "lat": 45.905471, "lng": 28.197076, "status": "occupied"},
{"id": 12, "zone": "Universitate", "lat": 45.905452, "lng": 28.196980, "status": "free"},
{"id": 13, "zone": "Universitate", "lat": 45.905433, "lng": 28.196885, "status": "occupied"},
{"id": 14, "zone": "Universitate", "lat": 45.905415, "lng": 28.196789, "status": "free"},
{"id": 15, "zone": "Universitate", "lat": 45.905396, "lng": 28.196693, "status": "occupied"},
{"id": 16, "zone": "Universitate", "lat": 45.905377, "lng": 28.196597, "status": "free"},
{"id": 17, "zone": "Universitate", "lat": 45.905358, "lng": 28.196502, "status": "occupied"},
{"id": 18, "zone": "Universitate", "lat": 45.905340, "lng": 28.196406, "status": "free"},
{"id": 19, "zone": "Universitate", "lat": 45.905321, "lng": 28.196310, "status": "free"},
{"id": 20, "zone": "Universitate", "lat": 45.905302, "lng": 28.196214, "status": "occupied"},
{"id": 21, "zone": "Universitate", "lat": 45.905283, "lng": 28.196119, "status": "free"},
{"id": 22, "zone": "Universitate", "lat": 45.905265, "lng": 28.196023, "status": "occupied"},
{"id": 23, "zone": "Universitate", "lat": 45.905246, "lng": 28.195927, "status": "free"},
{"id": 24, "zone": "Universitate", "lat": 45.905227, "lng": 28.195831, "status": "occupied"},
{"id": 25, "zone": "Universitate", "lat": 45.905208, "lng": 28.195736, "status": "free"},
{"id": 26, "zone": "Universitate", "lat": 45.905190, "lng": 28.195640, "status": "occupied"},
{"id": 27, "zone": "Universitate", "lat": 45.905171, "lng": 28.195544, "status": "free"},
{"id": 28, "zone": "Universitate", "lat": 45.905152, "lng": 28.195448, "status": "occupied"},
{"id": 29, "zone": "Universitate", "lat": 45.905133, "lng": 28.195353, "status": "free"},
{"id": 30, "zone": "Universitate", "lat": 45.905115, "lng": 28.195257, "status": "occupied"},
{"id": 31, "zone": "Universitate", "lat": 45.905096, "lng": 28.195161, "status": "free"},
{"id": 32, "zone": "Universitate", "lat": 45.905077, "lng": 28.195065, "status": "occupied"},
{"id": 33, "zone": "Universitate", "lat": 45.905058, "lng": 28.194970, "status": "free"},
{"id": 34, "zone": "Universitate", "lat": 45.905040, "lng": 28.194874, "status": "occupied"},
{"id": 35, "zone": "Universitate", "lat": 45.905021, "lng": 28.194780, "status": "free"},

#Gradinite
{"id": 36, "zone": "Gradinita", "lat": 45.903258, "lng": 28.198192, "status": "free"},
{"id": 37, "zone": "Gradinita", "lat": 45.903232, "lng": 28.198046, "status": "occupied"},
{"id": 38, "zone": "Gradinita", "lat": 45.903206, "lng": 28.197901, "status": "free"},
{"id": 39, "zone": "Gradinita", "lat": 45.903180, "lng": 28.197755, "status": "occupied"},
{"id": 40, "zone": "Gradinita", "lat": 45.903154, "lng": 28.197609, "status": "free"},
{"id": 41, "zone": "Gradinita", "lat": 45.903128, "lng": 28.197463, "status": "occupied"},
{"id": 42, "zone": "Gradinita", "lat": 45.903102, "lng": 28.197317, "status": "free"},
{"id": 43, "zone": "Gradinita", "lat": 45.903076, "lng": 28.197171, "status": "free"},
{"id": 44, "zone": "Gradinita", "lat": 45.903050, "lng": 28.197026, "status": "occupied"},
{"id": 45, "zone": "Gradinita", "lat": 45.903022, "lng": 28.196880, "status": "free"},

#parc
{"id": 46, "zone": "Parc", "lat": 45.903843, "lng": 28.188714, "status": "occupied"},
{"id": 47, "zone": "Parc", "lat": 45.903809, "lng": 28.188548, "status": "free"},
{"id": 48, "zone": "Parc", "lat": 45.903774, "lng": 28.188382, "status": "occupied"},
{"id": 49, "zone": "Parc", "lat": 45.903740, "lng": 28.188216, "status": "free"},
{"id": 50, "zone": "Parc", "lat": 45.903706, "lng": 28.188050, "status": "occupied"},
{"id": 51, "zone": "Parc", "lat": 45.903671, "lng": 28.187884, "status": "free"},
{"id": 52, "zone": "Parc", "lat": 45.903637, "lng": 28.187718, "status": "free"},
{"id": 53, "zone": "Parc", "lat": 45.903603, "lng": 28.187552, "status": "occupied"},
{"id": 54, "zone": "Parc", "lat": 45.903568, "lng": 28.187386, "status": "free"},
{"id": 55, "zone": "Parc", "lat": 45.903534, "lng": 28.187220, "status": "occupied"},
{"id": 56, "zone": "Parc", "lat": 45.903500, "lng": 28.187054, "status": "free"},
{"id": 57, "zone": "Parc", "lat": 45.903466, "lng": 28.186888, "status": "occupied"},
{"id": 58, "zone": "Parc", "lat": 45.903431, "lng": 28.186722, "status": "free"},
{"id": 59, "zone": "Parc", "lat": 45.903397, "lng": 28.186556, "status": "occupied"},
{"id": 60, "zone": "Parc", "lat": 45.903363, "lng": 28.186393, "status": "free"},

{"id": 61, "zone": "Parc", "lat": 45.903281, "lng": 28.186321, "status": "occupied"},
{"id": 62, "zone": "Parc", "lat": 45.903153, "lng": 28.186376, "status": "free"},
{"id": 63, "zone": "Parc", "lat": 45.903025, "lng": 28.186430, "status": "occupied"},
{"id": 64, "zone": "Parc", "lat": 45.902897, "lng": 28.186485, "status": "free"},
{"id": 65, "zone": "Parc", "lat": 45.902769, "lng": 28.186540, "status": "free"},
{"id": 66, "zone": "Parc", "lat": 45.902641, "lng": 28.186594, "status": "occupied"},
{"id": 67, "zone": "Parc", "lat": 45.902513, "lng": 28.186649, "status": "free"},
{"id": 68, "zone": "Parc", "lat": 45.902385, "lng": 28.186704, "status": "occupied"},
{"id": 69, "zone": "Parc", "lat": 45.902257, "lng": 28.186758, "status": "free"},
{"id": 70, "zone": "Parc", "lat": 45.902129, "lng": 28.186813, "status": "occupied"},
{"id": 71, "zone": "Parc", "lat": 45.902001, "lng": 28.186868, "status": "free"},
{"id": 72, "zone": "Parc", "lat": 45.901873, "lng": 28.186922, "status": "occupied"},
{"id": 73, "zone": "Parc", "lat": 45.901745, "lng": 28.186977, "status": "free"},
{"id": 74, "zone": "Parc", "lat": 45.901617, "lng": 28.187032, "status": "occupied"},
{"id": 75, "zone": "Parc", "lat": 45.901486, "lng": 28.187088, "status": "free"},

{"id": 76, "zone": "Parc", "lat": 45.901495, "lng": 28.187116, "status": "occupied"},
{"id": 77, "zone": "Parc", "lat": 45.901526, "lng": 28.187282, "status": "free"},
{"id": 78, "zone": "Parc", "lat": 45.901557, "lng": 28.187447, "status": "occupied"},
{"id": 79, "zone": "Parc", "lat": 45.901588, "lng": 28.187613, "status": "free"},
{"id": 80, "zone": "Parc", "lat": 45.901619, "lng": 28.187778, "status": "occupied"},
{"id": 81, "zone": "Parc", "lat": 45.901650, "lng": 28.187944, "status": "free"},
{"id": 82, "zone": "Parc", "lat": 45.901681, "lng": 28.188110, "status": "free"},
{"id": 83, "zone": "Parc", "lat": 45.901712, "lng": 28.188275, "status": "occupied"},
{"id": 84, "zone": "Parc", "lat": 45.901743, "lng": 28.188441, "status": "free"},
{"id": 85, "zone": "Parc", "lat": 45.901774, "lng": 28.188606, "status": "occupied"},
{"id": 86, "zone": "Parc", "lat": 45.901805, "lng": 28.188772, "status": "free"},
{"id": 87, "zone": "Parc", "lat": 45.901836, "lng": 28.188937, "status": "occupied"},
{"id": 88, "zone": "Parc", "lat": 45.901867, "lng": 28.189103, "status": "free"},
{"id": 89, "zone": "Parc", "lat": 45.901898, "lng": 28.189268, "status": "occupied"},
{"id": 90, "zone": "Parc", "lat": 45.901931, "lng": 28.189436, "status": "free"},

#scoli
{"id": 91, "zone": "Scoala", "lat": 45.903100, "lng": 28.191571, "status": "occupied"},
{"id": 92, "zone": "Scoala", "lat": 45.902953, "lng": 28.191639, "status": "free"},
{"id": 93, "zone": "Scoala", "lat": 45.902806, "lng": 28.191707, "status": "occupied"},
{"id": 94, "zone": "Scoala", "lat": 45.902659, "lng": 28.191774, "status": "free"},
{"id": 95, "zone": "Scoala", "lat": 45.902512, "lng": 28.191842, "status": "occupied"},
{"id": 96, "zone": "Scoala", "lat": 45.902365, "lng": 28.191909, "status": "free"},
{"id": 97, "zone": "Scoala", "lat": 45.902218, "lng": 28.191976, "status": "occupied"}
]



# PAGINI
@app.route("/")
def index():
    return render_template("index.html")

@app.route("/upload")
def upload_page():
    key = request.args.get("key")
    if key != "admin123":
        return "Acces interzis"
    return render_template("upload.html")

# API
@app.route("/api/spots")
def get_spots():
    return jsonify(parking_spots)

# ANALIZA VIDEO (doar pentru locul universitate)
def analyze_video(filepath):
    cap = cv2.VideoCapture(filepath)

    ok, first = cap.read()
    if not ok:
        return

    first_gray = cv2.cvtColor(first, cv2.COLOR_BGR2GRAY)
    first_gray = cv2.GaussianBlur(first_gray, (5,5), 3)

    detected = False

    while True:
        ok, frame = cap.read()
        if not ok:
            break

        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        gray = cv2.GaussianBlur(gray, (5,5), 3)

        diff = cv2.absdiff(first_gray, gray)

        for spot in parking_spots:
            if not spot.get("controlled_by_video"):
                continue

            x, y, w, h = spot["roi"]
            roi = diff[y:y+h, x:x+w]

            if roi.size == 0:
                continue

            val = int(np.sum(roi))

            # prag detectare mașină
            if val > 800000:
                detected = True

    cap.release()

    # aplicăm doar pe locul controlat
    for spot in parking_spots:
        if spot.get("controlled_by_video"):
            spot["status"] = "occupied" if detected else "free"

# UPLOAD VIDEO
@app.route("/api/upload-video", methods=["POST"])
def upload_video():
    if "video" not in request.files:
        return jsonify({"success": False, "message": "Nu ai selectat video"})

    file = request.files["video"]

    if file.filename == "":
        return jsonify({"success": False, "message": "Fișier invalid"})

    filename = secure_filename(file.filename)
    path = os.path.join("uploads", filename)
    file.save(path)

    analyze_video(path)

    return jsonify({
        "success": True,
        "message": "Video analizat. Locul a fost actualizat"
    })

# START SERVER
if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)