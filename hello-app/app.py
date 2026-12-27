from flask import Flask
import os

app = Flask(__name__)

@app.route("/")
def hello():
    greeting = os.getenv("GREETING", "Hello from Jenkins Pipeline v1!")
    data_dir = os.getenv("DATA_DIR", "/data")
    os.makedirs(data_dir, exist_ok=True)
    log_file = os.path.join(data_dir, "log.txt")
    with open(log_file, "a") as f:
        f.write("hit\n")
    with open(log_file, "r") as f:
        count = len(f.readlines())
    return f"{greeting} (Visits: {count})\n"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
