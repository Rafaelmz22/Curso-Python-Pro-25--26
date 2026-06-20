from flask import Flask, send_file
import webbrowser
import threading
import os

app = Flask(__name__)

DIR = os.path.dirname(os.path.abspath(__file__))


@app.route("/")
def index():
    return send_file(os.path.join(DIR, "weather.html"))


if __name__ == "__main__":
    threading.Timer(1.2, lambda: webbrowser.open("http://localhost:5000")).start()
    print("Servidor corriendo en http://localhost:5000")
    app.run(port=5000, debug=False)
