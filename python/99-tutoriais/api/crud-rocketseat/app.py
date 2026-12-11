from flask import Flask, request
from models.task import Task

app = Flask(__name__)

tasks = []

@app.route("/tasks", methods=["POST"])
def create_task():
    data = request.get_json()
    print(data)
    return {}


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=8008,
        debug=True
    )