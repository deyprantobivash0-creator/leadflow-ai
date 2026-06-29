from flask import Flask, render_template, request, jsonify, send_file
import pandas as pd

from backend.tools.ai_service import generate_outreach
from backend.tools.history_tool import (
    save_history,
    get_history,
    clear_history
)

app = Flask(
    __name__,
    template_folder="frontend/templates"
)


@app.route("/")
def home():

    return render_template("index.html")


@app.route("/generate", methods=["POST"])
def generate():

    data = request.json

    company = data["company"]

    result = generate_outreach(company)

    save_history(
        company,
        result
    )

    return jsonify({
        "reply": result
    })


@app.route("/history")
def history():

    history_data = get_history()

    return jsonify(
        history_data
    )


@app.route("/export")
def export():

    history_data = get_history()

    df = pd.DataFrame(history_data)

    csv_file = "lead_history.csv"

    df.to_csv(
        csv_file,
        index=False
    )

    return send_file(
        csv_file,
        as_attachment=True,
        download_name="lead_history.csv"
    )


@app.route("/clear")
def clear():

    clear_history()

    return jsonify({
        "message":"History cleared successfully"
    })


if __name__=="__main__":
    app.run(debug=True)