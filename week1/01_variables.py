# Week 1, exercise 1: variables
# Press the Run triangle (top right in VS Code) to run this file.
# The numbers come from your Duru Export CV entry: heating time 40 -> 34 minutes.

machine = "dyeing machine"
heating_before = 40

print(machine)
print(heating_before)

# Write your code below this line.

# 1. Make a variable called heating_after that holds the new heating time.

heating_after = 34
print(heating_after)

# 2. Make minutes_saved. Work it out from your two variables, don't type the answer.

minutes_saved = heating_before - heating_after
print(minutes_saved)

# 3. Make percent_saved: the minutes saved as a percentage of the old heating time.

percent_saved = (minutes_saved / heating_before) * 100
# 4. Print minutes_saved and percent_saved.

print(percent_saved)