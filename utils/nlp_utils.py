import re
import random
from datetime import datetime
import spacy

from utils.translator import translate_to_regional
from train_model import classify_risk, state_season_thresholds

# Load spaCy model (run: python -m spacy download en_core_web_sm)
nlp = spacy.load("en_core_web_sm")

VALID_SEASONS = ["summer", "monsoon", "winter", "post-monsoon", "annual"]

def parse_query(question, model=None, label_map=None):
    """
    Real-time LOCAL climate risk NLP parser.
    - Extracts State, Year, Season
    - Uses NDVI, NDWI, LST if given (model prediction)
    - Defaults year/season if missing
    - Simulates NDVI/NDWI/LST if not provided
    - Always returns risk classification and bilingual output when a valid state is found
    """
    q = question.strip()
    q_lower = q.lower()

    # 1️⃣ Check for climate-related keywords
    climate_keywords = ["risk", "climate", "ndvi", "ndwi", "lst", "land surface temperature"]
    if not any(k in q_lower for k in climate_keywords):
        return "❌ This question is not related to climate risk. Please ask about NDVI, NDWI, LST, state, year, or season."

    # 2️⃣ Extract numeric NDVI, NDWI, LST if given
    values = {}
    for key in ["ndvi", "ndwi", "lst"]:
        match = re.search(rf"{key}\s*=\s*([-+]?\d*\.\d+|\d+)", q_lower)
        if match:
            values[key.upper()] = float(match.group(1))

    # 3️⃣ Build lowercase state list from thresholds
    valid_states = list({st.lower() for st, _ in state_season_thresholds.keys()})

    # 4️⃣ Detect state via spaCy NER
    state = None
    doc = nlp(q)
    for ent in doc.ents:
        if ent.label_ in ["GPE", "LOC"] and ent.text.lower() in valid_states:
            for s, _ in state_season_thresholds.keys():
                if s.lower() == ent.text.lower():
                    state = s
                    break

    # 5️⃣ Fallback: match state via substring search in query text
    if not state:
        for vs in valid_states:
            if vs in q_lower:
                for s, _ in state_season_thresholds.keys():
                    if s.lower() == vs:
                        state = s
                        break
                if state:
                    break

    # 6️⃣ Extract year via regex or spaCy
    year = None
    for ent in doc.ents:
        if ent.label_ == "DATE":
            year_match = re.search(r"(20\d{2})", ent.text)
            if year_match:
                year = int(year_match.group())

    # 7️⃣ Extract season from query
    season = None
    for se in VALID_SEASONS:
        if se in q_lower:
            season = se.capitalize()
            break

    # 8️⃣ Defaults for missing year/season
    if not year:
        year = datetime.now().year
    if not season:
        season = "Annual"

    # 9️⃣ If no state detected → stop
    if not state:
        return "❌ Could not detect the state. Please include a valid Indian state in your question."

    # 🔟 If NDVI/NDWI/LST provided → use ML model (if available)
    if all(k in values for k in ["NDVI", "NDWI", "LST"]) and model and label_map:
        ndvi, ndwi, lst = values["NDVI"], values["NDWI"], values["LST"]
        pred_idx = model.predict([[ndvi, ndwi, lst]])[0]
        label = label_map.get(pred_idx, "Unknown")
        return f"📊 NDVI={ndvi}, NDWI={ndwi}, LST={lst}°C → Predicted Risk: **{label}**"

    # 1️⃣1️⃣ Simulate NDVI/NDWI/LST if not provided
    if season.lower() == "summer":
        ndvi = round(random.uniform(0.15, 0.40), 3)
        ndwi = round(random.uniform(0.05, 0.20), 3)
        lst = round(random.uniform(35, 45), 1)
    elif season.lower() == "monsoon":
        ndvi = round(random.uniform(0.45, 0.70), 3)
        ndwi = round(random.uniform(0.25, 0.45), 3)
        lst = round(random.uniform(25, 35), 1)
    elif season.lower() == "winter":
        ndvi = round(random.uniform(0.35, 0.60), 3)
        ndwi = round(random.uniform(0.15, 0.35), 3)
        lst = round(random.uniform(15, 30), 1)
    else:  # Annual / Post-Monsoon default
        ndvi = round(random.uniform(0.30, 0.65), 3)
        ndwi = round(random.uniform(0.15, 0.40), 3)
        lst = round(random.uniform(20, 35), 1)

    # 1️⃣2️⃣ Classify risk using state-season thresholds
    threshold_risk = classify_risk(ndvi, ndwi, lst, state, season)
    RECOMMENDATIONS = {
        "High": "🌳 Plant trees and restore water bodies urgently.",
        "Medium": "🛠️ Implement mild conservation actions.",
        "Low": "✅ Area is stable. Monitor regularly."
    }
    recommendation = RECOMMENDATIONS.get(threshold_risk, "")

    # 1️⃣3️⃣ Translate to local language
    local_risk, local_rec = translate_to_regional(state, threshold_risk, recommendation)

    # 1️⃣4️⃣ Return formatted bilingual response
    return (
        f"📍 State: {state}\n"
        f"📅 Year: {year}\n"
        f"⛅ Season: {season}\n"
        f"📊 NDVI: {ndvi}, NDWI: {ndwi}, LST: {lst}°C\n"
        f"🧠 Risk Level (EN): {threshold_risk} — {recommendation}\n"
        f"🌏 Risk Level (Local): {local_risk} — {local_rec}"
    )
