def round_robin(processes, burst_time, quantum):
    n = len(processes)
    rem_bt = burst_time[:] 
    waiting_time = [0] * n
    t = 0  # current time

    while True:
        done = True
        for i in range(n):
            if rem_bt[i] > 0:
                done = False
                if rem_bt[i] > quantum:
                    t += quantum
                    rem_bt[i] -= quantum
                else:
                    t += rem_bt[i]
                    waiting_time[i] = t - burst_time[i]
                    rem_bt[i] = 0
        if done:
            break

    turnaround_time = [burst_time[i] + waiting_time[i] for i in range(n)]

    print("Process\tBurst Time\tWaiting Time\tTurnaround Time")
    for i in range(n):
        print(f"P{i+1}\t{burst_time[i]}\t\t{waiting_time[i]}\t\t{turnaround_time[i]}")

    print(f"\nAverage Waiting Time: {sum(waiting_time)/n:.2f}")
    print(f"Average Turnaround Time: {sum(turnaround_time)/n:.2f}")
processes = [1, 2, 3, 4]
burst_time = [21, 3, 6, 2]
quantum = 4
round_robin(processes, burst_time, quantum)
