# Week 1, exercise 2: lists
# Practice data, made up for this exercise: heating times in minutes for similar batches.

heating_before = [41, 39, 40, 42, 38]
heating_after = [35, 33, 34, 34, 34]

# Write your code below this line.

#first batch

print(heating_before[0])

batch_count = len(heating_before)
print(batch_count)

# AVERAGES

average_before = sum(heating_before) / batch_count
average_after = sum(heating_after) / len(heating_after)

print(average_before)
print(average_after)

# 4. Percentage saved
percent_saved = (average_before - average_after) / average_before * 100
print(percent_saved)

# 1. Print the first batch in heating_before.

# 2. Make batch_count: how many batches are in heating_before. Print it.

# 3. Make average_before and average_after. Print them.

# 4. Make percent_saved from the two averages. Print it.
