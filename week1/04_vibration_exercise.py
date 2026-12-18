# Week 1, exercise 4: vibration monitoring (BUILDING mode)
# Rules: try each part yourself for 20–30 min before asking. Ask for a HINT, not the answer.
# Data: pump vibration velocity in mm/s, one reading per minute (made up for practice).
# Zones are a simplified version of the ISO 10816 vibration-severity bands.

vibration = [1.9, 2.4, 3.1, 6.8, 7.4, 7.9, 2.2, 11.5, 12.0, 4.0]


# PART 1. Return the zone for one reading:
#   below 2.8           -> "GOOD"
#   2.8 up to below 7.1 -> "ACCEPTABLE"
#   7.1 up to below 11.2 -> "UNSATISFACTORY"
#   11.2 and above      -> "UNACCEPTABLE"
# Watch the boundaries: 2.8 itself is ACCEPTABLE, not GOOD.

# Zone boundaries: fixed rules from the standard, so constants, outside the function
GOOD_BELOW = 2.8
ACCEPTABLE_BELOW = 7.1
UNSATISFACTORY_BELOW = 11.2


def classify_vibration(v):           # one slot: the reading changes every call
    if v < GOOD_BELOW:               # tested in order from the smallest boundary up
        return "GOOD"
    elif v < ACCEPTABLE_BELOW:       # only reached if v >= 2.8
        return "ACCEPTABLE"
    elif v < UNSATISFACTORY_BELOW:   # only reached if v >= 7.1
        return "UNSATISFACTORY"
    else:                            # everything left over: v >= 11.2
        return "UNACCEPTABLE"
        
# PART 2. Return (minute, value) of the highest reading WITHOUT using max().
# If the list is empty, return None.

def worst_reading(values):
    if len(values) == 0:             # empty list: no readings, so no answer
        return None

    best_minute = 0                  # notepad starts with the first reading
    best_value = values[0]

    for minute, v in enumerate(values):   # walk the list, one (minute, reading) at a time
        if v > best_value:                # bigger than the notepad?
            best_minute = minute          # yes: overwrite both lines of the notepad
            best_value = v

    return best_minute, best_value   # after the loop (note the indentation): the overall best

# PART 3 (harder, interview-style). Return the length of the LONGEST run of
# consecutive readings at or above `limit`. Empty list or no such readings -> 0.
# Example: [1, 8, 9, 2, 8] with limit 5 -> 2   (the 8, 9 run)
# Think it through on paper first: what do you need to remember as you walk the list?

def longest_run_above(values, limit):
    pass


# ---------- Checks: don't edit below. Run the file; fix until you see "All checks passed". ----------
# A failing check stops the program with an AssertionError: read the traceback to find which line failed.

assert classify_vibration(1.9) == "GOOD"
assert classify_vibration(2.8) == "ACCEPTABLE"        # boundary
assert classify_vibration(7.1) == "UNSATISFACTORY"    # boundary
assert classify_vibration(11.2) == "UNACCEPTABLE"     # boundary
assert classify_vibration(12.0) == "UNACCEPTABLE"

assert worst_reading(vibration) == (8, 12.0)
assert worst_reading([3.0]) == (0, 3.0)
assert worst_reading([]) is None

assert longest_run_above(vibration, 7.1) == 2
assert longest_run_above(vibration, 3.0) == 4
assert longest_run_above(vibration, 20) == 0
assert longest_run_above([], 5) == 0
assert longest_run_above([1, 8, 9, 2, 8], 5) == 2

print("All checks passed")
