
import streamlit as st
import matplotlib.pyplot as plt
import random

st.title("Dynamic Resource Scheduling — Portfolio Workload Balancer")

st.markdown("Upload or use sample portfolios to run the scheduling heuristic and visualize resource usage & idle time.")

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

def sample_portfolios():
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

    return {"Portfolio 1": p1, "Portfolio 2": p2, "Portfolio 3": p3}

portfolios = sample_portfolios()
choice = st.selectbox("Choose a portfolio", list(portfolios.keys()))

resources = st.slider("Total Available Resources", 3, 10, 5)

if st.button("Run Scheduler"):
    usage, idle, max_idle, avg_idle = schedule_portfolio(portfolios[choice], resources)

    st.subheader("Performance Metrics")
    st.write(f"**Maximum Idle Time:** {max_idle}")
    st.write(f"**Average Idle Time:** {avg_idle:.2f}")

    st.subheader("Resource Usage Over Time")
    plt.figure()
    plt.plot(range(len(usage)), usage)
    plt.xlabel("Time")
    plt.ylabel("Resources Used")
    st.pyplot(plt.gcf())

    st.subheader("Idle Resources Over Time")
    plt.figure()
    plt.plot(range(len(idle)), idle)
    plt.xlabel("Time")
    plt.ylabel("Idle Resources")
    st.pyplot(plt.gcf())

st.info("To deploy: Upload this file to GitHub and launch it on Streamlit Cloud.")
