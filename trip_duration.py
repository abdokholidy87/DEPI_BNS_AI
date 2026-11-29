from statistics import mean

training_times = [20, 30, 40]
test_times = [25, 35]

prediction = mean(training_times)
errors = [abs(actual - prediction) for actual in test_times]

print(f"Predicted time: {prediction:.1f} minutes")
print(f"Mean absolute error: {mean(errors):.1f} minutes")
