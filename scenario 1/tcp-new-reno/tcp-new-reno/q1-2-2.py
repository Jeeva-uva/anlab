import pandas as pd
import plotly.graph_objects as go


def compute_throughput(rx_file):
    """
    Compute delivery rate (throughput) from next-rx.data.
    Assumes file format: time   cumulative_bytes_received
    """

    # Load next-rx data
    rx = pd.read_csv(rx_file, sep=r"\s+", header=None, names=["time", "bytes"])

    # Compute delta bytes / delta time
    rx["delta_bytes"] = rx["bytes"].diff()
    rx["delta_time"] = rx["time"].diff()

    # Throughput in bytes/sec
    rx["throughput_Bps"] = rx["delta_bytes"] / rx["delta_time"]

    # Convert to Mbps
    rx["throughput_Mbps"] = (rx["throughput_Bps"] * 8) / 1e6

    # Remove NaN from first diff
    rx = rx.dropna()

    return rx


def plot_inflight_and_throughput(inflight_file, rx_file):
    # Load inflight
    inflight = pd.read_csv(
        inflight_file, sep=r"\s+", header=None, names=["time", "inflight"]
    )

    # Compute throughput
    rx = compute_throughput(rx_file)

    # Plot both
    fig = go.Figure()

    # Inflight curve
    fig.add_trace(
        go.Scatter(
            x=inflight["time"],
            y=inflight["inflight"],
            mode="lines",
            name="INFLIGHT (Bytes)",
            yaxis="y1",
        )
    )

    # Throughput curve
    fig.add_trace(
        go.Scatter(
            x=rx["time"],
            y=rx["throughput_Mbps"],
            mode="lines",
            name="Throughput (Mbps)",
            yaxis="y2",
        )
    )

    # Layout with dual axes
    fig.update_layout(
        title="Q1.2: INFLIGHT and Delivery Rate (Throughput) Over Time",
        xaxis_title="Time (s)",
        yaxis=dict(title="INFLIGHT (Bytes)", side="left"),
        yaxis2=dict(title="Throughput (Mbps)", overlaying="y", side="right"),
        template="plotly_white",
        legend=dict(font=dict(size=12)),
    )

    fig.show()


plot_inflight_and_throughput("TcpNewReno-inflight.txt", "TcpNewReno-next-rx.data")
