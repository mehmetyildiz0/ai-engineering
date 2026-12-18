# Week 1, lesson 3 (worked example): control flow + functions
# Real use: turn raw temperature readings from a dyeing machine into alarms.
# How to use: read each comment, run the file, then change a value and PREDICT the output before re-running.

readings = [78.2, 81.5, 96.0, 99.4, 85.1, 102.3, 88.0]  # °C, one reading per minute
LIMIT = 95.0  # alarm threshold; CAPITALS = convention for a constant you never reassign


# ---------- 1. A function: a named, reusable piece of logic ----------

def is_too_hot(temp, limit):   # def defines a function; temp and limit are its parameters (inputs)
    return temp > limit        # return sends a value back to the caller; a comparison gives True/False


print(is_too_hot(99.4, LIMIT))  # True:  99.4 > 95.0
print(is_too_hot(80.0, LIMIT))  # False


# ---------- 2. if / elif / else: choose one branch ----------

def classify(temp, warn, trip):
    """Return 'OK', 'WARN' or 'TRIP' for one reading."""  # docstring: says what the function does
    if temp >= trip:        # tested first. Order matters: the most severe case must come first
        return "TRIP"       # return also EXITS the function, so nothing below runs
    elif temp >= warn:      # only reached if the test above was False
        return "WARN"
    else:                   # reached only if every test above was False
        return "OK"


# ---------- 3. for loop: repeat for every item ----------

alarm_count = 0                                  # running total, starts at zero
for minute, temp in enumerate(readings):         # enumerate yields (index, value): (0, 78.2), (1, 81.5), ...
    status = classify(temp, warn=90, trip=100)   # keyword arguments: clearer than classify(temp, 90, 100)
    print(f"minute {minute}: {temp:.1f} °C -> {status}")  # f-string: {} inserts values; :.1f = 1 decimal place
    if status != "OK":                           # != means "not equal"
        alarm_count += 1                         # shorthand for alarm_count = alarm_count + 1

print("readings needing attention:", alarm_count)  # 3


# ---------- 4. Early return: stop as soon as you know the answer ----------

def first_trip(values, trip):
    """Minute of the first reading at or above trip, or None if there isn't one."""
    for minute, temp in enumerate(values):
        if temp >= trip:
            return minute   # found it: leave the loop AND the function immediately
    return None             # only reached if the loop finished without finding one; None = "no value"


print(first_trip(readings, 100))  # 5
print(first_trip(readings, 200))  # None


# ---------- 5. Returning two values ----------

def coolest(values):
    """(minute, temp) of the lowest reading, found without using min()."""
    best_minute = 0              # assume the first reading is the lowest...
    best_temp = values[0]
    for minute, temp in enumerate(values):
        if temp < best_temp:     # ...and replace it whenever something lower appears
            best_minute = minute
            best_temp = temp
    return best_minute, best_temp   # two values come back together as a pair (a "tuple")


print(coolest(readings))  # (0, 78.2)
