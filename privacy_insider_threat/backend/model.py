def detect_risk(login_time, files, device):
    """
    Analyzes behavior and returns:
    1. Risk Level (Low/Medium/High)
    2. List of specific Alert Messages
    """
    risk_score = 0
    alerts = []

    # --- RULE 1: Time Analysis ---
    # Suspicious hours: Before 6 AM or after 10 PM
    if login_time < 6 or login_time > 22:
        risk_score += 2
        alerts.append(("Unusual Login Time detected", "Medium"))

    # --- RULE 2: Volume Analysis ---
    # Downloading more than 500 files is suspicious
    if files > 500:
        risk_score += 3
        alerts.append(("Massive File Download (>500)", "High"))
    elif files > 200:
        risk_score += 1
        alerts.append(("High File Volume Detected", "Medium"))

    # --- RULE 3: Device Analysis ---
    # Only "Office PC" is fully trusted
    if device.lower() != "office pc":
        risk_score += 1
        alerts.append(("Unrecognized Device Used", "Low"))
        
        # High risk if untrusted device takes many files
        if files > 100:
            risk_score += 2
            alerts.append(("Data Exfiltration Risk on Personal Device", "High"))

    # --- CALCULATE FINAL RISK ---
    if risk_score >= 4:
        final_risk = "High"
    elif risk_score >= 2:
        final_risk = "Medium"
    else:
        final_risk = "Low"

    return final_risk, alerts
    # Rule 1: Time Analysis
    if login_time < 6 or login_time > 22:
        score += 2
        alerts.append(("Unusual login time", "Medium"))

    # Rule 2: Volume Analysis
    if files > 500:
        score += 3
        alerts.append(("High file access", "High"))

    # Rule 3: Device Context
    if device.lower() in ["mobile", "laptop"]:
        score += 1
        alerts.append(("Untrusted device", "Low"))

    # Risk Scoring
    if score >= 5:
        risk = "High"
    elif score >= 3:
        risk = "Medium"
    else:
        risk = "Low"

    return risk, alerts