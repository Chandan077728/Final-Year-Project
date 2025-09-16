import json
import joblib
from flask import Flask, render_template, request

# Import your translator and updated NLP parser
from utils.translator import translate_to_regional
from utils.nlp_utils import parse_query
from utils.forecast_model import forecast_ndvi_ndwi
from train_model import state_season_thresholds, classify_risk

app = Flask(__name__)

# Load trained model and label map from your training artifacts
model = joblib.load("model.joblib")
label_map = joblib.load("label_map.joblib")

# Recommendations in English
RECOMMENDATIONS = {
    "High": "🌳 Plant trees and restore water bodies urgently.",
    "Medium": "🛠️ Implement mild conservation actions.",
    "Low": "✅ Area is stable. Monitor regularly."
}

# --------------------------
# Home route
# --------------------------
@app.route("/")
def home():
    return render_template("index.html")

# --------------------------
# Predict route
# --------------------------
@app.route("/predict", methods=["POST"])
def predict():
    try:
        form_data = request.form
        state = form_data["state"]
        year = form_data["year"]
        season = form_data["season"]
        ndvi = float(form_data["ndvi"])
        ndwi = float(form_data["ndwi"])
        lst = float(form_data["lst"])
    except Exception:
        return "Missing or invalid input for prediction", 400

    # Get model prediction
    pred_idx = model.predict([[ndvi, ndwi, lst]])[0]
    model_risk = label_map.get(pred_idx, "Unknown")

    # Get threshold-based risk classification dynamically from state-season thresholds
    threshold_risk = classify_risk(ndvi, ndwi, lst, state, season)
    recommendation = RECOMMENDATIONS.get(threshold_risk, "")

    # Translate risk and recommendation into local language (bilingual output)
    risk_local, rec_local = translate_to_regional(state, threshold_risk, recommendation)

    return render_template(
        "result.html",
        state=state,
        year=year,
        season=season,
        risk_level=threshold_risk,
        recommendation=recommendation,
        risk_level_kn=risk_local,
        recommendation_kn=rec_local,
        forecast_result=None,
        query_result=f"Model Risk: {model_risk} | Threshold Risk: {threshold_risk}",
        forecast_labels=None,
        forecast_values=None,
        forecast_target=None
    )

# --------------------------
# Forecast route
# --------------------------
@app.route("/forecast", methods=["POST"])
def forecast():
    state = request.form["forecast_state"]
    year = request.form.get("forecast_year")
    season = request.form.get("forecast_season")
    target = request.form["target"]

    labels, values, msg = forecast_ndvi_ndwi(state, target, year, season)

    return render_template(
        "result.html",
        state=state,
        year=year,
        season=season,
        forecast_result=msg,
        forecast_labels=json.dumps(labels) if labels else None,
        forecast_values=json.dumps(values) if values else None,
        forecast_target=target
    )

# --------------------------
# NLP Query route with robust NLP parser
# --------------------------
@app.route("/query", methods=["POST"])
def query():
    question = request.form.get("question")
    if not question:
        return "Ask a climate-related question", 400

    # Use advanced spaCy powered NLP parse_query that:
    # - Detects state with fallback substring search
    # - Defaults year and season when missing
    # - Uses ML model if NDVI/NDWI/LST present
    # - Simulates values and classifies risk otherwise
    # - Returns bilingual results
    answer = parse_query(question, model, label_map)

    return render_template(
        "result.html",
        query_result=answer,
        state=None,
        year=None,
        season=None,
        risk_level=None,
        recommendation=None,
        risk_level_kn=None,
        recommendation_kn=None,
        forecast_result=None,
        forecast_labels=None,
        forecast_values=None,
        forecast_target=None
    )

# --------------------------
# Run Flask app
# --------------------------
if __name__ == "__main__":
    app.run(debug=True)
