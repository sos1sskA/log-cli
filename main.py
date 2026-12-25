with open("data/input.txt", "r", encoding="utf-8") as f:
    logs = f.read().splitlines()

log_calls = {}
for log in logs:
    date_part, time_part, raw_level, path, raw_status, duration = log.split()
    level = raw_level.strip("[]")
    status = int(raw_status)
    log_calls[log] = {
        "level": level,
        "path": path,
        "status": status,
    }
