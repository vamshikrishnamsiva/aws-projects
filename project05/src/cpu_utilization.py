import time

def simulate_cpu_spike(duration=60, cpu_percent=80):
    """
    Simulates high CPU utilization on the server to trigger CloudWatch Alarms.
    
    :param duration: Total duration of the simulation in seconds
    :param cpu_percent: Target percentage of CPU utilization to simulate
    """
    print(f"Simulating CPU spike at target ~{cpu_percent}% for {duration} seconds...")
    start_time = time.time()

    # Calculate iterations to achieve desired CPU utilization
    target_percent = cpu_percent / 100
    total_iterations = int(target_percent * 5_000_000)

    # Perform intensive arithmetic calculations to drive CPU usage
    for _ in range(total_iterations):
        result = 0
        for i in range(1, 1001):
            result += i

    # Wait for the remainder of the time window
    elapsed_time = time.time() - start_time
    remaining_time = max(0, duration - elapsed_time)
    if remaining_time > 0:
        time.sleep(remaining_time)

    print(f"CPU spike simulation completed after {time.time() - start_time:.2f} seconds.")

if __name__ == '__main__':
    # Trigger high CPU load (80%) for 60 seconds to cross the 45% CloudWatch threshold
    simulate_cpu_spike(duration=60, cpu_percent=80)
