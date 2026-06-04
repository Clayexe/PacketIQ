import os
import json
from reportlab.lib import colors
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import Image, Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle


def create_pdf(report_data):
    os.makedirs("reports", exist_ok=True)
    report_path = "reports/report.pdf"

    styles = getSampleStyleSheet()
    body_style = styles["BodyText"]
    heading_style = styles["Heading1"]
    subheading_style = ParagraphStyle(
        "SubHeading",
        parent=styles["Heading2"],
        spaceBefore=12,
        spaceAfter=6,
    )

    summary_path = "reports/summary.json"
    with open(summary_path, "w", encoding="utf-8") as metadata_file:
        json.dump(report_data, metadata_file, indent=2)

    doc = SimpleDocTemplate(report_path, pagesize=letter)
    story = []

    story.append(Paragraph("Network Traffic Analysis Report", heading_style))
    story.append(Spacer(1, 12))

    story.append(Paragraph(f"Total packets captured: {report_data['total_packets']}", body_style))
    story.append(Paragraph(f"Captured at: {report_data['captured_at']}", body_style))
    story.append(Spacer(1, 12))

    story.append(Paragraph("Detected Alerts", subheading_style))
    alert_text = report_data["alerts"] or ["No alerts detected."]
    for alert in alert_text:
        story.append(Paragraph(alert, body_style))
    story.append(Spacer(1, 12))

    story.append(Paragraph("Protocol Summary", subheading_style))
    protocol_rows = [["Protocol", "Count", "Percentage"]]
    for protocol, count, percentage in report_data["protocol_summary"]:
        protocol_rows.append([protocol, str(count), f"{percentage:.1f}%"])

    protocol_table = Table(protocol_rows, colWidths=[150, 80, 80])
    protocol_table.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, 0), colors.lightgrey),
                ("TEXTCOLOR", (0, 0), (-1, 0), colors.black),
                ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
                ("ALIGN", (1, 1), (-1, -1), "CENTER"),
            ]
        )
    )
    story.append(protocol_table)
    story.append(Spacer(1, 12))

    story.append(Paragraph("Top Source IPs", subheading_style))
    ip_rows = [["Source IP", "Packet Count"]]
    for ip, count in report_data["top_source_ips"]:
        ip_rows.append([ip, str(count)])

    ip_table = Table(ip_rows, colWidths=[220, 90])
    ip_table.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, 0), colors.lightgrey),
                ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
                ("ALIGN", (1, 1), (-1, -1), "CENTER"),
            ]
        )
    )
    story.append(ip_table)
    story.append(Spacer(1, 18))

    if os.path.exists(report_data["chart_path"]):
        story.append(Paragraph("Protocol Distribution Chart", subheading_style))
        story.append(Image(report_data["chart_path"], width=400, height=240))

    doc.build(story)
    return report_path
