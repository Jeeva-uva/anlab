import pandas as pd
import plotly.graph_objects as go


def tcp_plot_multiple_plotly(files, labels, title="TCP Parameters Over Time"):
    """
    AN 2025 Lab 1 Example:
        Plot multiple TCP-related data files on a single interactive Plotly figure.

    Parameters:
    - files: List of data files. Each file should contain two columns
             (time, value) separated by whitespace.
    - labels: List of labels corresponding to each file, used for the legend.
    - title: Title of the plot (optional).
    """
    fig = go.Figure()

    for file, label in zip(files, labels):
        try:
            # whitespace-separated data (supports multiple spaces or tabs)
            data = pd.read_csv(file, sep=r"\s+", header=None, names=["time", "value"])

            # data = data.iloc[::10]
            # data = data[(data["time"] >= 80) & (data["time"] <= 105)]
            data = data[(data["time"] >= 10)]

            # line + marker trace
            fig.add_trace(
                go.Scatter(
                    x=data["time"], y=data["value"], mode="lines+markers", name=label
                )
            )
        except Exception as e:
            print(f"Error reading file {file}: {e}")

    fig.update_layout(
        title=title,
        xaxis_title="Time (seconds)",
        yaxis_title="Value",
        template="plotly_white",
        legend=dict(font=dict(size=12)),
    )

    fig.update_xaxes(showgrid=True)
    fig.update_yaxes(showgrid=True)

    fig.show()


# 1) Single curve: SSTH
files = ["TcpNewReno-ssth.txt"]
labels = ["SSTH"]
tcp_plot_multiple_plotly(files, labels, title="TCP Parameters: SSTH Over Time")


# 2) Two curves: InFlight and CWND
# files = ["TcpNewReno-inflight.txt", "TcpNewReno-cwnd.txt"]
# labels = ["InFlight", "CWND"]
# tcp_plot_multiple_plotly(
#     files, labels, title="TCP Parameters: InFlight, CWND Over Time"
# )
