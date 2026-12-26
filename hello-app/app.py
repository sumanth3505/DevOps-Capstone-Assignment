from flask import Flask
import os

app = Flask(__name__)

@app.route("/")
def hello():
    greeting = os.getenv("GREETING", "Hello from DevOps!")
    os.makedirs("/data", exist_ok=True)
    with open("/data/log.txt", "a") as f:
        f.write("hit\n")
    with open("/data/log.txt", "r") as f:
        count = len(f.readlines())
    return f"{greeting} (Visits: {count})\n"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
