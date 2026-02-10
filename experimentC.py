"""
Experiment C: Increased RTT 250ms (Q1.7) - Group 13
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
plot(["TcpNewReno_HighRTT-ssth.data"], ["SSTH (High RTT)"],
     "Experiment C (Q1.7): SSTH Over Time (0-300s)",
     save_path="lab1-group13-task1-experimentC-question1.1.png")

plot(["TcpNewReno_HighRTT-ssth.data"], ["SSTH (High RTT)"],
     "Experiment C (Q1.7): SSTH Zoomed (0-30s)",
     time_range=(0, 30), downsample=10,
     save_path="lab1-group13-task1-experimentC-question1.1-zoomed.png")

# Q1.2 InFlight
plot(["TcpNewReno_HighRTT-inflight.data"], ["InFlight (High RTT)"],
     "Experiment C (Q1.7): InFlight Over Time (0-300s)",
     save_path="lab1-group13-task1-experimentC-question1.2.png")

# Q1.3 CWND
plot(["TcpNewReno_HighRTT-cwnd.data"], ["CWND (High RTT)"],
     "Experiment C (Q1.7): CWND Over Time (0-300s)",
     save_path="lab1-group13-task1-experimentC-question1.3.png")

# Comparisons: Scenario 1 vs Exp C
plot(["scenario 1/tcp-new-reno/tcp-new-reno/TcpNewReno-ssth.data", "TcpNewReno_HighRTT-ssth.data"],
     ["SSTH (Scenario 1)", "SSTH (Exp C)"],
     "Comparison: SSTH - Scenario 1 vs Exp C",
     save_path="lab1-group13-task1-experimentC-comparison-question1.1.png")

plot(["scenario 1/tcp-new-reno/tcp-new-reno/TcpNewReno-inflight.data", "TcpNewReno_HighRTT-inflight.data"],
     ["InFlight (Scenario 1)", "InFlight (Exp C)"],
     "Comparison: InFlight - Scenario 1 vs Exp C",
     save_path="lab1-group13-task1-experimentC-comparison-question1.2.png")

plot(["scenario 1/tcp-new-reno/tcp-new-reno/TcpNewReno-cwnd.data", "TcpNewReno_HighRTT-cwnd.data"],
     ["CWND (Scenario 1)", "CWND (Exp C)"],
     "Comparison: CWND - Scenario 1 vs Exp C",
     save_path="lab1-group13-task1-experimentC-comparison-question1.3.png")

print("✅ Experiment C complete")
