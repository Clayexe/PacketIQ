from datetime import datetime
import json
import os

from analyzer import analyze_packets
from detector import detect_port_scan
from exporter import create_pdf
from sniffer import start_capture
from visualizer import protocol_chart

os.makedirs("reports", exist_ok=True)
os.makedirs("data", exist_ok=True)

print("Capturing packets...")

packets = start_capture(100)

stats = analyze_packets(packets)

alerts = detect_port_scan(packets)

chart_path = protocol_chart(stats["protocols"])

total_packets = len(packets)
protocol_summary = []
for protocol, count in stats["protocols"].most_common():
    percentage = count / total_packets * 100 if total_packets else 0
    protocol_summary.append((str(protocol), count, percentage))

summary_data = {
    "captured_at": datetime.utcnow().isoformat() + "Z",
    "total_packets": total_packets,
    "chart_path": chart_path,
    "report_path": "reports/report.pdf",
    "alerts": alerts,
    "protocol_summary": protocol_summary,
    "top_source_ips": stats["source_ips"].most_common(10),
}

summary_json_path = "reports/summary.json"
with open(summary_json_path, "w", encoding="utf-8") as summary_file:
    json.dump(summary_data, summary_file, indent=2)

report_path = create_pdf(summary_data)

print("Analysis Complete!")
print(f"Report saved: {report_path}")
print(f"Summary metadata saved: {summary_json_path}")
print("Alerts:")
for alert in alerts:
    print(f"- {alert}")