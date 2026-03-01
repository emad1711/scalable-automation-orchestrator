import statistics
import json
import time
from services.automation_runner import run_automation_session
def run_batch(size=250):
    results = []

    print(f"Starting batch of {size} sessions...")

    for i in range(size):
        print(f"Running session {i+1}/{size}")
        session_result = run_automation_session()
        results.append(session_result)

    scores = [r["score"] for r in results if r["score"]]

    report = {
        "total_sessions": size,
        "average_score": round(statistics.mean(scores), 3),
        "min_score": min(scores),
        "max_score": max(scores),
        "above_0_9_count": len([s for s in scores if s >= 0.9]),
        "distribution": {
            "0.7-0.8": len([s for s in scores if 0.7 <= s < 0.8]),
            "0.8-0.9": len([s for s in scores if 0.8 <= s < 0.9]),
            "0.9+": len([s for s in scores if s >= 0.9])
        }
    }

    with open("batch_report.json", "w") as f:
        json.dump(report, f, indent=4)

    return report