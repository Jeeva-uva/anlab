"""
Experiment A: TCP without SACK (Q1.5) - Group 13
"""
import pandas as pd
import plotly.graph_objects as go

def plot(files, labels, title, time_range=None, downsample=100, save_path=None):
    fig = go.Figure()
    for file, label in zip(files, labels):
        try:
            data = pd.read_csv(file, sep=r"\s+", header=None, names=["time", "value"])
            if time_range:
                data = data[(data["time"] >= time_range[0]) & (data["time"] <= time_range[1])]
            if downsample > 1:
                data = data.iloc[::downsample]
            fig.add_trace(go.Scatter(x=data["time"], y=data["value"], mode="lines", name=label))
        except Exception as e:
            print(f"Error: {e}")
    fig.update_layout(title=title, xaxis_title="Time (s)", yaxis_title="Value", template="plotly_white")
    if save_path:
        fig.write_image(save_path, width=1200, height=600, scale=2)
        print(f"Saved: {save_path}")
    else:
        fig.show()

# Q1.1 SSTH
plot(["TcpNewReno_NoSACK-ssth.data"], ["SSTH (NoSACK)"],
     "Experiment A (Q1.5): SSTH Over Time (0-300s)",
     save_path="lab1-group13-task1-experimentA-question1.1.png")

plot(["TcpNewReno_NoSACK-ssth.data"], ["SSTH (NoSACK)"],
     "Experiment A (Q1.5): SSTH Zoomed (1.5s-5.0s)",
     time_range=(1.5, 5.0), downsample=10,
     save_path="lab1-group13-task1-experimentA-question1.1-zoomed.png")

# Q1.2 InFlight
plot(["TcpNewReno_NoSACK-inflight.data"], ["InFlight (NoSACK)"],
     "Experiment A (Q1.5): InFlight Over Time (0-300s)",
     save_path="lab1-group13-task1-experimentA-question1.2.png")

# Q1.3 CWND
plot(["TcpNewReno_NoSACK-cwnd.data"], ["CWND (NoSACK)"],
     "Experiment A (Q1.5): CWND Over Time (0-300s)",
     save_path="lab1-group13-task1-experimentA-question1.3.png")

# Comparisons: Scenario 1 vs Experiment A
plot(["scenario 1/tcp-new-reno/tcp-new-reno/TcpNewReno-ssth.data", "TcpNewReno_NoSACK-ssth.data"],
     ["SSTH (Scenario 1)", "SSTH (Exp A)"],
     "Comparison: SSTH - Scenario 1 vs Exp A",
     save_path="lab1-group13-task1-experimentA-comparison-question1.1.png")

plot(["scenario 1/tcp-new-reno/tcp-new-reno/TcpNewReno-ssth.data", "TcpNewReno_NoSACK-ssth.data"],
     ["SSTH (Scenario 1)", "SSTH (Exp A)"],
     "Comparison: SSTH Zoomed (1.5s-5.0s)",
     time_range=(1.5, 5.0), downsample=10,
     save_path="lab1-group13-task1-experimentA-comparison-question1.1-zoomed.png")

plot(["scenario 1/tcp-new-reno/tcp-new-reno/TcpNewReno-inflight.data", "TcpNewReno_NoSACK-inflight.data"],
     ["InFlight (Scenario 1)", "InFlight (Exp A)"],
     "Comparison: InFlight - Scenario 1 vs Exp A",
     save_path="lab1-group13-task1-experimentA-comparison-question1.2.png")

plot(["scenario 1/tcp-new-reno/tcp-new-reno/TcpNewReno-cwnd.data", "TcpNewReno_NoSACK-cwnd.data"],
     ["CWND (Scenario 1)", "CWND (Exp A)"],
     "Comparison: CWND - Scenario 1 vs Exp A",
     save_path="lab1-group13-task1-experimentA-comparison-question1.3.png")

print("✅ Experiment A complete")
