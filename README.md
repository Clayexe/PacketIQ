# PacketIQ

A Python packet capture and analysis tool that captures live network traffic, summarizes protocol usage and source IP activity, detects likely port scans, and exports results as image and PDF files.

## Features

- Live packet capture using `scapy`
- Protocol frequency analysis
- Source IP aggregation
- Simple port scan detection
- Protocol chart export to `reports/protocol_chart.png`
- PDF summary export to `reports/report.pdf`

## Requirements

- Python 3.8 or newer
- `pip`
- Windows users: install `Npcap` for packet capture
- Windows users: run the analyzer with Administrator privileges to allow live sniffing

## Installation

From the repository root or this project folder:

```powershell
cd "k:\Python work"
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r "PacketIQ\requirements.txt"
```

From macOS or Linux:

```bash
source .venv/bin/activate
pip install -r "PacketIQ/requirements.txt"
```

### Windows packet capture support

Install Npcap from:
- https://nmap.org/npcap/

## Usage

```powershell
cd "k:\Python work\PacketIQ"
python main.py
```

## Output

The analyzer writes:

- `reports/protocol_chart.png`
- `reports/report.pdf`
- `reports/summary.json`
- console alerts for possible port scans

## Project files

- `sniffer.py` — capture packets
- `analyzer.py` — summarize protocol and IP data
- `detector.py` — detect port scan activity
- `visualizer.py` — generate chart output
- `exporter.py` — generate PDF report
- `main.py` — orchestrates capture, analysis, visualization, and export

## Notes

- `reports/` and `data/` are created automatically if needed.
- Run with elevated permissions on Windows for packet capture.
