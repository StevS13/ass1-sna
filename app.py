from flask import Flask, render_template
from datetime import datetime

app = Flask(__name__)

@app.route("/")
def index():
    now = datetime.now()
    data = {
        "day": now.strftime("%A"),
        "date": now.strftime("%d %B %Y"),
        "time": now.strftime("%H:%M:%S")
    }
    return render_template("index.html", data=data)

if __name__ == "__main__":
    app.run(debug=True)
