# Simple App Data Analyzer

# Sample simulated app data (like network events)
events = [
    {"action": "view_post", "status": 200},
    {"action": "like_post", "status": 200},
    {"action": "comment", "status": 500},
    {"action": "view_post", "status": 200},
]

def analyze_events(events):
    total = len(events)
    success = 0
    failed = 0

    for event in events:
        if event["status"] == 200:
            success += 1
        else:
            failed += 1

    print("Total Events:", total)
    print("Successful Events:", success)
    print("Failed Events:", failed)

# Run analysis
analyze_events(events)
