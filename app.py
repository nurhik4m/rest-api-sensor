from flask import Flask, jsonify

app = Flask(__name__)

sensor = [
    {"id": 1, "kelembapan": 30},
    {"id": 2, "kelembapan": 60},
    {"id": 3, "kelembapan": 90},
    {"id": 4, "kelembapan": 40},
    {"id": 5, "kelembapan": 10}
]

@app.get("/sensor")
def get_sensor():
    return jsonify(sensor)

if __name__ == "__main__":
    app.run(host="0.0.0.0",debug=True)