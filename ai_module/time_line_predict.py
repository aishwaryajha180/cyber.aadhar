# ai_module/time_line_predict.py

def predict_timeline(user):
    timeline = []

    # Add education timeline
    for edu in user.get("education", []):
        year = edu.get("year")
        institution = edu.get("school") or edu.get("college", "N/A")
        stage = edu.get("stage", "Education")
        if year:
            timeline.append({
                "year": year,
                "event": f"Completed {stage} from {institution}"
            })

    # Add job history timeline
    for job in user.get("jobs", []):
        from_year = job.get("from", "0000").split("-")[0]
        if from_year.isdigit():
            timeline.append({
                "year": int(from_year),
                "event": f"Started as {job.get('role', 'Employee')} at {job.get('company', 'Unknown')}"
            })

    # Add awards with year inferred
    for award in user.get("awards", []):
        for word in award.split():
            if word.isdigit() and len(word) == 4:
                timeline.append({
                    "year": int(word),
                    "event": f"Awarded: {award}"
                })
                break  # Only take first 4-digit year

    # Add a simple future prediction
    timeline.append({
        "year": 2025,
        "event": "Likely promotion/change in job"
    })

    # Sort timeline by year
    return sorted(timeline, key=lambda x: x['year'])
