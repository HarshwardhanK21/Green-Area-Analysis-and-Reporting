def classify_hazard(green_percentage):
    """
    Classifies environmental hazard level based on green area percentage.
    """

    if green_percentage >= 40:
        hazard_level = "Safe"
        message = "Good green cover. Environment is healthy."

    elif 20 <= green_percentage < 40:
        hazard_level = "Moderate"
        message = "Moderate green cover. Improvement recommended."

    else:
        hazard_level = "Hazardous"
        message = "Low green cover. Environmental risk detected."

    return hazard_level, message
