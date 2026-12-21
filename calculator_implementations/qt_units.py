# qt_units.py (shared by all five QT calculators)
def qt_in_msec(value, unit):
    u = unit.strip().lower()
    if u in ("msec", "ms", "millisecond", "milliseconds"):
        return value
    if u in ("sec", "s", "second", "seconds"):
        return value * 1000
    raise ValueError(f"unsupported QT interval unit: {unit!r}")

def heart_rate_bpm(value, unit):
    if unit.strip().lower() in ("beats per minute", "bpm", "/min"):
        return value
    raise ValueError(f"unsupported heart rate unit: {unit!r}")