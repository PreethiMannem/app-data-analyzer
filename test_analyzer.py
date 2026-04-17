from analyzer import analyze_events

def test_sample():
    events = [
        {"action": "test", "status": 200},
        {"action": "test", "status": 500}
    ]
    analyze_events(events)
