import random, time
import matplotlib.pyplot as plt

start_time = time.time()

#number of trials
total_trials = 1000*20

#insert any list u want
items = [1, 4, 6, 11, 15, 19, 22, 24, 34, 38, 250, 47, 51, 59, 63, 67, 76, 80, 87, 91, 96]

expected_avg = sum(items)/len(items)
print(f"Expected average: {expected_avg}")

total = 0

x_vals = []  # trial number
y_vals = []  # running average

for i in range(total_tries):
    random_item = random.choice(items)
    total += random_item
    now_prob = total / (i + 1)
    
    x_vals.append(i + 1)
    y_vals.append(now_prob)

end_time = time.time()
print(f"Time taken: {end_time-start_time:.2f}s")

# Plot the graph
plt.figure(figsize=(15, 8))
plt.plot(x_vals, y_vals, label="Running Average", color='blue')
plt.axhline(expected_avg, color='red', linestyle='--', label=f"Expected Value ({expected_avg})")

plt.title("Convergence to Expected Value (Law of Large Numbers)")
plt.xlabel("Number of Trials")
plt.ylabel("Running Average")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()

