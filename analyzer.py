def analyze_log(file_path):
    stats = {
        "INFO": 0,
        "WARNING": 0,
        "ERROR": 0,
        "errors": {}
    }

    with open(file_path, "r") as f:
        for line in f:
            if line.startswith("INFO"):
                stats["INFO"] += 1
            elif line.startswith("WARNING"):
                stats["WARNING"] += 1
            elif line.startswith("ERROR"):
                stats["ERROR"] += 1
                msg = line.strip()
                stats["errors"][msg] = stats["errors"].get(msg, 0) + 1

    return stats