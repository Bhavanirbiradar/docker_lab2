import time

print("Starting CPU-intensive task...")
start = time.time()

# Run a CPU-heavy loop for ~30 seconds
while time.time() - start < 30:
    x = 0
    for i in range(1000000):
        x += i * i

print("Task completed!")

