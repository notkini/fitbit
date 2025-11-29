from pathlib import Path
import json
from datetime import datetime

RAW_DIR = Path("data/raw")
PROCESSED_DIR = Path("data/processed")
PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

def process_file(path: Path):
    with open(path) as f:
        events = json.load(f)

    per_user = {}
    for e in events:
        uid = e["user"]["user_id"]
        steps = e["activity"]["steps"]
        hr = e["heartrate"]["restingHeartRate"]

        if uid not in per_user:
            per_user[uid] = {"steps_sum": 0, "hr_sum": 0, "count": 0}

        per_user[uid]["steps_sum"] += steps
        per_user[uid]["hr_sum"] += hr
        per_user[uid]["count"] += 1

    batch_time = datetime.utcnow().isoformat()
    summary = [
        {
            "user_id": uid,
            "avg_steps": agg["steps_sum"] / agg["count"],
            "avg_resting_hr": agg["hr_sum"] / agg["count"],
            "batch_time": batch_time,
        }
        for uid, agg in per_user.items()
    ]

    out_path = PROCESSED_DIR / f"summary_{path.stem}.json"
    with open(out_path, "w") as f:
        for row in summary:
            f.write(json.dumps(row) + "\n")
    print(f"Processed {path.name} -> {out_path.name}")


def main():
    for path in RAW_DIR.glob("fitbit_events_*.json"):
        process_file(path)

if __name__ == "__main__":
    main()
