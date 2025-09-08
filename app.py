from flask import Flask, render_template
import os
from datetime import datetime
import fill_forms

app = Flask(__name__)
DASHBOARD_DIR = "filled_forms"

@app.route("/")
def dashboard():
    fill_forms.run()  # generate PDFs

    files = []
    for f in os.listdir(DASHBOARD_DIR):
        if f.endswith(".pdf"):
            path = os.path.join(DASHBOARD_DIR, f)
            timestamp = os.path.getmtime(path)
            files.append({
                "name": f,
                "path": f"filled_forms/{f}",
                "date": datetime.fromtimestamp(timestamp).strftime("%Y-%m-%d %H:%M:%S")
            })

    files = sorted(files, key=lambda x: x["date"], reverse=True)
    return render_template("dashboard.html", files=files)

if __name__ == "__main__":
    app.run(debug=True)
