import random
from datetime import datetime

def forecast_ndvi_ndwi(state, target, year=None, season=None):
    """
    Simulated forecast for NDVI/NDWI with seasonal realism.
    
    Returns:
        labels  -> list of forecast years
        values  -> forecast values
        message -> summary string with state, season, and year
    """
    state = state.title()
    target = target.lower()

    # Default to current year if not provided
    if year is None or year == "" or not str(year).isdigit():
        year = datetime.now().year
    else:
        year = int(year)

    if not season:
        season = "Annual"

    # Choose base ranges depending on target & season
    if target == "ndvi":
        if season.lower() == "summer":
            base_min, base_max = 0.20, 0.45  # lower vegetation
        elif season.lower() == "monsoon":
            base_min, base_max = 0.45, 0.75  # lush vegetation
        elif season.lower() == "winter":
            base_min, base_max = 0.35, 0.65  # moderate-high
        else:
            base_min, base_max = 0.30, 0.65  # default annual
        base = random.uniform(base_min, base_max)
        variation = 0.05

    elif target == "ndwi":
        if season.lower() == "summer":
            base_min, base_max = 0.05, 0.25  # dryer soils
        elif season.lower() == "monsoon":
            base_min, base_max = 0.25, 0.50  # wetter terrain
        elif season.lower() == "winter":
            base_min, base_max = 0.15, 0.35  # mild moisture
        else:
            base_min, base_max = 0.10, 0.40  # default annual
        base = random.uniform(base_min, base_max)
        variation = 0.03

    else:
        return None, None, "❌ Forecasting is supported only for NDVI and NDWI."

    # Generate forecast for next 4 years from given year
    years = [year + i for i in range(4)]
    values = [round(base + random.uniform(-variation, variation), 3) for _ in years]

    # Make sure values are clipped within realistic ranges
    if target == "ndvi":
        values = [min(max(v, -1), 1) for v in values]
    elif target == "ndwi":
        values = [min(max(v, -1), 1) for v in values]

    message = (
        f"📈 Forecasted {target.upper()} trend for {state} — {season} {year}: "
        f"values likely between {min(values):.3f}–{max(values):.3f}."
    )

    labels = [str(y) for y in years]
    return labels, values, message
