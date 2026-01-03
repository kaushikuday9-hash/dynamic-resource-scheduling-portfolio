
import random
from collections import defaultdict
import matplotlib.pyplot as plt

# -----------------------------
# Define sample project portfolios
# -----------------------------

def create_sample_portfolios():
    portfolios = []

    p1 = [
        [("A1", 3, 2), ("A2", 2, 1), ("A3", 4, 2)],
        [("B1", 2, 1), ("B2", 5, 3)]
    ]

    p2 = [
        [("C1", 4, 2), ("C2", 3, 2), ("C3", 2, 1), ("C4", 5, 3)],
        [("D1", 6, 2), ("D2", 3, 1)],
        [("E1", 2, 1), ("E2", 4, 2), ("E3", 3, 2)]
    ]

    p3 = []
    for proj in range(4):
        project = []
        for t in range(5):
            duration = random.randint(2, 6)
            demand = random.randint(1, 3)
            project.append((f"P{proj+1}T{t+1}", duration, demand))
        p3.append(project)

    portfolios.extend([p1, p2, p3])
    return portfolios


# -----------------------------
# Scheduling heuristic
# -----------------------------

def schedule_portfolio(portfolio, total_resources=5):
    time = 0
    active = []
    tasks = []

    for project in portfolio:
        for task in project:
            tasks.append({
                "id": task[0],
                "duration": task[1],
                "remaining": task[1],
                "demand": task[2],
                "started": False,
                "finished": False
            })

    timeline_usage = []

    while any(not t["finished"] for t in tasks) or active:
        for t in list(active):
            t["remaining"] -= 1
            if t["remaining"] <= 0:
                t["finished"] = True
                active.remove(t)

        used = sum(t["demand"] for t in active)
        available = total_resources - used

        candidates = [t for t in tasks if (not t["started"] and not t["finished"])]
        candidates.sort(key=lambda x: (-x["demand"], x["duration"]))

        for t in candidates:
            if t["demand"] <= available:
                t["started"] = True
                active.append(t)
                available -= t["demand"]

        used_now = sum(t["demand"] for t in active)
        timeline_usage.append(used_now)
        time += 1

    idle_times = [total_resources - u for u in timeline_usage]
    max_idle = max(idle_times) if idle_times else 0
    avg_idle = sum(idle_times) / len(idle_times) if idle_times else 0

    return timeline_usage, idle_times, max_idle, avg_idle


# -----------------------------
# Experiment runner + charts
# -----------------------------

def run_experiments():
    portfolios = create_sample_portfolios()

    results = []
    for i, portfolio in enumerate(portfolios, start=1):
        usage, idle, max_idle, avg_idle = schedule_portfolio(portfolio)

        plt.figure()
        plt.plot(range(len(usage)), usage)
        plt.xlabel("Time")
        plt.ylabel("Resources Used")
        plt.savefig(f"portfolio_{i}_usage.png")
        plt.close()

        plt.figure()
        plt.plot(range(len(idle)), idle)
        plt.xlabel("Time")
        plt.ylabel("Idle Resources")
        plt.savefig(f"portfolio_{i}_idle.png")
        plt.close()

        results.append((max_idle, avg_idle))

    return results


if __name__ == "__main__":
    results = run_experiments()
    for i, (mx, avg) in enumerate(results, start=1):
        print(f"Portfolio {i} -> Max Idle: {mx}, Avg Idle: {avg:.2f}")
