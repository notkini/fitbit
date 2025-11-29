import os
import json
import random
import time
from datetime import datetime

# Ensure output folder exists
os.makedirs("data/raw", exist_ok=True)

NUM_USERS = 100          # users per batch
INTERVAL_SECONDS = 5 * 60   # 5 minutes

def generate_user_event(user_id: int) -> dict:
    """Simulate one user's current Fitbit-style metrics."""
    now = datetime.utcnow().isoformat()

    steps = random.randint(0, 2000)
    calories_out = random.randint(50, 200)
    sedentary_minutes = random.randint(0, 60)
    lightly_active = random.randint(0, 40)
    fairly_active = random.randint(0, 20)
    very_active = random.randint(0, 10)

    resting_hr = random.randint(55, 80)
    sleep_minutes = random.choice([0, 0, 0, random.randint(10, 60)])  # usually awake

    return {
        "user": {
            "user_id": user_id,
            "age": random.randint(18, 55),
            "gender": random.choice(["MALE", "FEMALE"])
        },
        "timestamp": now,
        "activity": {
            "steps": steps,
            "caloriesOut": calories_out,
            "sedentaryMinutes": sedentary_minutes,
            "lightlyActiveMinutes": lightly_active,
            "fairlyActiveMinutes": fairly_active,
            "veryActiveMinutes": very_active
        },
        "heartrate": {
            "restingHeartRate": resting_hr
        },
        "sleep": {
            "minutesAsleep": sleep_minutes
        }
    }

def generate_batch():
    """Generate one batch of events for all users and save to a JSON file."""
    events = [generate_user_event(uid) for uid in range(1, NUM_USERS + 1)]
    run_ts = datetime.utcnow().strftime("%Y%m%dT%H%M%S")
    out_path = f"data/raw/fitbit_events_{run_ts}.json"
    with open(out_path, "w") as f:
        json.dump(events, f, indent=2)
    print(f"[{run_ts}] Generated {len(events)} events -> {out_path}")

if __name__ == "__main__":
    while True:
        generate_batch()
        print(f"Sleeping for {INTERVAL_SECONDS/60} minutes...")
        time.sleep(INTERVAL_SECONDS)
