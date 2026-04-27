SEVERITY_LABELS = {
    0: "Safe",
    2: "Low",
    4: "Medium",
    6: "High",
}

FLAG_THRESHOLD = 2  # Severity >= 2 in any category triggers a flag


def severity_label(severity: int) -> str:
    """Convert a numeric severity (0, 2, 4, 6) to a human-readable label."""
    return SEVERITY_LABELS.get(severity, f"Unknown ({severity})")


def is_flagged(safety_results: dict, threshold: int = FLAG_THRESHOLD) -> bool:
    """Return True if any category severity meets or exceeds the threshold."""
    return any(info.get("severity", 0) >= threshold for info in safety_results.values())