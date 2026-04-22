def interval_scheduling(intervals):
    # Sort intervals based on their finish time
    intervals.sort(key=lambda x: x[1])
    print('sorted interval by end time : ',intervals)
    selected_intervals = []
    last_end_time = float('-inf')

    for interval in intervals:
        start, end = interval
        if start >= last_end_time:  # Non-overlapping condition
            selected_intervals.append(interval)
            last_end_time = end  # Update the last finished time

    return selected_intervals

# Example usage:
intervals = [(1, 3), (2, 5), (3, 9), (6, 8), (8, 11)]
optimal_intervals = interval_scheduling(intervals)
print("Selected Intervals:", optimal_intervals)
