from flask import Flask, request, jsonify
from sklearn.linear_model import LinearRegression
import numpy as np

app = Flask(__name__)

# Обучаем простую модель при старте сервера
model = LinearRegression()
X_train = np.array([[1], [2], [3], [4], [5]])
y_train = np.array([2, 4, 6, 8, 10])
model.fit(X_train, y_train)


@app.route("/")
def health():
    return jsonify({"status": "ok", "message": "ML API is running"})


@app.route("/predict", methods=["POST"])
def predict():
    data = request.get_json()

    if not data or "x" not in data:
        return jsonify({"error": "Provide JSON with key 'x'"}), 400

    x = np.array([[data["x"]]])
    prediction = model.predict(x)[0]
    return jsonify({"input": data["x"], "prediction": round(float(prediction), 4)})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
