from flask import Flask
import socket

app = Flask(__name__)

@app.route("/")
def home():
    return f"Hello, This is my app Rohit. Container ID: {socket.gethostname()}"

if __name__ == "__main__":
    app.run(debug=True)