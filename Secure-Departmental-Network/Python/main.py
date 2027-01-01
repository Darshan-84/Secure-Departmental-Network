import csv
import sys
from pathlib import Path
from collections import defaultdict
import statistics

BASE = Path(__file__).resolve().parent
INPUT = BASE / "measurements.csv"
OUT = BASE / "output"

REQUIRED = [
    "scenario", "trial", "secure_attempts", "secure_successes",
    "file_size_mb", "file_transfer_time_s", "response_time_ms",
    "packets_sent", "packets_received", "total_bytes", "payload_bytes"
]

def number(row, key, row_num):
    try:
        value = float(row[key])
    except (ValueError, KeyError, TypeError):
        raise ValueError(f"Row {row_num}: invalid or missing value for {key}")
    return value

def load_rows():
    if not INPUT.exists():
        raise FileNotFoundError(f"Create {INPUT.name} using the provided CSV template.")
    with INPUT.open(newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        missing = [c for c in REQUIRED if c not in (reader.fieldnames or [])]
        if missing:
            raise ValueError("CSV is missing columns: " + ", ".join(missing))
        rows = list(reader)
    if not rows:
        raise ValueError("measurements.csv is empty. Enter actual Packet Tracer test observations.")
    return rows

def analyze(rows):
    groups = defaultdict(list)
    for i, row in enumerate(rows, start=2):
        scenario = (row.get("scenario") or "").strip().title()
        if scenario not in {"Low", "Medium", "High"}:
            raise ValueError(f"Row {i}: scenario must be Low, Medium, or High.")
        values = {k: number(row, k, i) for k in REQUIRED[2:]}
        if values["secure_attempts"] < 0 or values["secure_successes"] < 0:
            raise ValueError(f"Row {i}: secure attempts/successes cannot be negative.")
        if values["secure_successes"] > values["secure_attempts"]:
            raise ValueError(f"Row {i}: secure successes cannot exceed attempts.")
        if values["packets_sent"] <= 0:
            raise ValueError(f"Row {i}: packets_sent must be > 0.")
        if values["packets_received"] < 0 or values["packets_received"] > values["packets_sent"]:
            raise ValueError(f"Row {i}: received packets must be between 0 and sent packets.")
        if values["total_bytes"] < 0 or values["payload_bytes"] < 0:
            raise ValueError(f"Row {i}: byte values cannot be negative.")
        if values["total_bytes"] > 0 and values["payload_bytes"] > values["total_bytes"]:
            raise ValueError(f"Row {i}: total_bytes cannot be less than payload_bytes.")
        if values["file_transfer_time_s"] < 0 or values["response_time_ms"] < 0:
            raise ValueError(f"Row {i}: time values cannot be negative.")
        groups[scenario].append(values)

    results = []
    for scenario in ["Low", "Medium", "High"]:
        items = groups.get(scenario, [])
        if not items:
            continue
        attempts = sum(x["secure_attempts"] for x in items)
        successes = sum(x["secure_successes"] for x in items)
        sent = sum(x["packets_sent"] for x in items)
        received = sum(x["packets_received"] for x in items)
        total = sum(x["total_bytes"] for x in items)
        payload = sum(x["payload_bytes"] for x in items)
        results.append({
            "scenario": scenario,
            "secure_communication_rate_pct": round(100 * successes / attempts, 2) if attempts else 0,
            "avg_file_transfer_time_s": round(statistics.mean(x["file_transfer_time_s"] for x in items), 3),
            "avg_response_time_ms": round(statistics.mean(x["response_time_ms"] for x in items), 3),
            "packet_delivery_ratio_pct": round(100 * received / sent, 2),
            "communication_overhead_pct": round(100 * (total - payload) / payload, 2) if payload > 0 else None,
            "trials": len(items)
        })
    return results

def save_results(results):
    OUT.mkdir(exist_ok=True)
    output_csv = OUT / "summary.csv"
    with output_csv.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(results[0].keys()))
        writer.writeheader()
        writer.writerows(results)

    try:
        import matplotlib.pyplot as plt
    except ImportError:
        print("matplotlib not installed. Run: python -m pip install matplotlib")
        print(f"Summary saved to: {output_csv}")
        return

    metrics = [
        ("secure_communication_rate_pct", "Successful secure communication rate (%)"),
        ("avg_file_transfer_time_s", "Average file transfer time (s)"),
        ("avg_response_time_ms", "Average response time (ms)"),
        ("packet_delivery_ratio_pct", "Packet delivery ratio (%)"),
        ("communication_overhead_pct", "Communication overhead (%)")
    ]
    labels = [r["scenario"] for r in results]
    for key, title in metrics:
        plt.figure(figsize=(7, 4))
        plt.bar(labels, [r[key] if r[key] is not None else 0 for r in results])
        plt.title(title)
        plt.xlabel("Traffic condition")
        plt.ylabel(title)
        plt.tight_layout()
        plt.savefig(OUT / f"{key}.png", dpi=160)
        plt.close()
    print(f"Summary and charts saved in: {OUT}")

def main():
    try:
        rows = load_rows()
        results = analyze(rows)
        save_results(results)
        print("\nRESULTS (based only on the CSV observations supplied):")
        for r in results:
            print(r)
    except Exception as exc:
        print(f"ERROR: {exc}")
        sys.exit(1)

if __name__ == "__main__":
    main()
