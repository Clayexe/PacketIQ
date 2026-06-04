import os
import matplotlib.pyplot as plt

PROTOCOL_NAMES = {
    1: "ICMP",
    2: "IGMP",
    6: "TCP",
    17: "UDP",
    41: "IPv6",
    46: "RSVP",
    47: "GRE",
    50: "ESP",
    51: "AH",
    58: "ICMPv6",
    89: "OSPF",
}


def protocol_name(protocol_number):
    return PROTOCOL_NAMES.get(protocol_number, f"Proto {protocol_number}")


def protocol_chart(protocols):
    os.makedirs("reports", exist_ok=True)
    output_path = "reports/protocol_chart.png"

    total_packets = sum(protocols.values())
    if total_packets == 0:
        fig, ax = plt.subplots(figsize=(8, 5))
        ax.text(0.5, 0.5, "No packet data available", ha="center", va="center", fontsize=14)
        ax.axis("off")
        plt.title("Protocol Distribution")
        plt.tight_layout()
        plt.savefig(output_path, dpi=150)
        plt.close()
        return output_path

    labels = [protocol_name(p) for p in protocols.keys()]
    values = list(protocols.values())

    fig, ax = plt.subplots(figsize=(10, 6))
    color_count = len(labels)
    colors = plt.cm.tab20.colors[:color_count]
    bars = ax.bar(labels, values, color=colors)

    ax.set_title("Protocol Distribution")
    ax.set_xlabel("Protocol")
    ax.set_ylabel("Packet Count")
    ax.grid(axis="y", linestyle="--", alpha=0.4)

    for bar, value in zip(bars, values):
        percentage = value / total_packets * 100
        ax.annotate(
            f"{value}\n{percentage:.1f}%",
            xy=(bar.get_x() + bar.get_width() / 2, value),
            xytext=(0, 6),
            textcoords="offset points",
            ha="center",
            va="bottom",
            fontsize=9,
        )

    plt.tight_layout()
    plt.savefig(output_path, dpi=150)
    plt.close()
    return output_path