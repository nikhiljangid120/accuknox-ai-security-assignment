#!/usr/bin/env python3
"""
Assignment 1.2 — Data Processing and Visualization
Fetches student test scores from a REST API endpoint, validates the payload,
computes summary statistics (mean, min, max), and generates a bar chart.

If --api-url is not provided, spins up an ephemeral local HTTP REST server
serving sample_data/student_scores.json so the script runs reproducibly offline
or behind strict firewalls while still exercising real HTTP GET + JSON parsing.
"""

from __future__ import annotations

import argparse
import http.server
import json
import logging
import statistics
import threading
import urllib.request
from pathlib import Path

import matplotlib.pyplot as plt

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
)
logger = logging.getLogger(__name__)

BASE_DIR = Path(__file__).resolve().parent
SAMPLE_JSON = BASE_DIR / "sample_data" / "student_scores.json"
DEFAULT_CHART_PATH = BASE_DIR / "outputs" / "student_scores_bar_chart.png"


def start_local_mock_api(json_path: Path) -> tuple[http.server.ThreadingHTTPServer, str]:
    """Start a lightweight ephemeral REST API server for reproducible demos."""
    payload = json_path.read_bytes()

    class ScoresHandler(http.server.BaseHTTPRequestHandler):
        def do_GET(self) -> None:
            if self.path == "/api/v1/scores":
                self.send_response(200)
                self.send_header("Content-Type", "application/json")
                self.send_header("Content-Length", str(len(payload)))
                self.end_headers()
                self.wfile.write(payload)
            else:
                self.send_response(404)
                self.end_headers()

        def log_message(self, format: str, *args: object) -> None:  # noqa: A002
            return  # Keep stdout clean

    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), ScoresHandler)
    port = server.server_address[1]
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    return server, f"http://127.0.0.1:{port}/api/v1/scores"


def fetch_scores(api_url: str, timeout_sec: int = 10) -> tuple[str, list[tuple[str, float]]]:
    """Fetch and validate student score records from a REST API."""
    req = urllib.request.Request(api_url, headers={"Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=timeout_sec) as resp:
        if resp.status != 200:
            raise RuntimeError(f"API returned status {resp.status}")
        data = json.loads(resp.read().decode("utf-8"))

    assessment = str(data.get("assessment") or "Student Test Scores")
    raw_students = data.get("students")
    if not isinstance(raw_students, list) or not raw_students:
        raise ValueError("API response must contain a non-empty 'students' list")

    validated: list[tuple[str, float]] = []
    for entry in raw_students:
        name = str(entry.get("name") or "").strip()
        score = float(entry["score"])
        if not name:
            continue
        if not (0.0 <= score <= 100.0):
            raise ValueError(f"Out-of-range score for {name}: {score}")
        validated.append((name, score))

    return assessment, validated


def render_bar_chart(
    assessment: str,
    students: list[tuple[str, float]],
    avg_score: float,
    output_path: Path,
) -> None:
    """Create a clean, annotated bar chart of student scores with average line."""
    output_path.parent.mkdir(parents=True, exist_ok=True)
    names = [s[0] for s in students]
    scores = [s[1] for s in students]

    plt.style.use("dark_background")
    fig, ax = plt.subplots(figsize=(10, 5.8), dpi=300)
    fig.patch.set_facecolor("#0B0F17")
    ax.set_facecolor("#111827")

    colors = ["#10B981" if s >= avg_score else "#3B82F6" for s in scores]
    bars = ax.bar(names, scores, color=colors, width=0.58, edgecolor="#1F2937", linewidth=1.2)

    ax.axhline(
        avg_score,
        color="#F59E0B",
        linestyle="--",
        linewidth=1.8,
        label=f"Class Average: {avg_score:.2f}",
    )

    for bar, score in zip(bars, scores):
        ax.text(
            bar.get_x() + bar.get_width() / 2,
            bar.get_height() + 1.5,
            f"{score:.1f}",
            ha="center",
            va="bottom",
            fontsize=9.5,
            fontweight="bold",
            color="#F9FAFB",
        )

    ax.set_title(f"{assessment} — Score Distribution", fontsize=14, fontweight="bold", pad=14, color="#F9FAFB")
    ax.set_ylabel("Score (out of 100)", fontsize=11, color="#D1D5DB")
    ax.set_ylim(0, 108)
    ax.grid(axis="y", linestyle=":", alpha=0.35, color="#4B5563")
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    plt.xticks(rotation=22, ha="right", fontsize=9.5, color="#E5E7EB")
    ax.legend(loc="lower right", frameon=True, facecolor="#1F2937", edgecolor="#374151")

    plt.tight_layout()
    fig.savefig(output_path, dpi=300)
    plt.close(fig)


def main() -> None:
    parser = argparse.ArgumentParser(description="Fetch student scores from API, compute average, and plot bar chart.")
    parser.add_argument("--api-url", default=None, help="Optional external REST API URL")
    parser.add_argument("--output", type=Path, default=DEFAULT_CHART_PATH, help="Output chart PNG path")
    args = parser.parse_args()

    server = None
    api_url = args.api_url
    if not api_url:
        server, api_url = start_local_mock_api(SAMPLE_JSON)
        logger.info("Started local REST API at %s", api_url)

    try:
        assessment, students = fetch_scores(api_url)
    finally:
        if server is not None:
            server.shutdown()
            server.server_close()

    scores = [s[1] for s in students]
    avg_score = statistics.mean(scores)
    logger.info("Processed %d students | Average: %.2f | Min: %.1f | Max: %.1f", len(scores), avg_score, min(scores), max(scores))

    render_bar_chart(assessment, students, avg_score, args.output)
    logger.info("Saved bar chart to %s", args.output)


if __name__ == "__main__":
    main()
