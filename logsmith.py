#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
🔥 LogSmith-CLI - Intelligent Log Analysis & Anomaly Detection Engine
轻量级终端智能日志分析与异常检测引擎
Zero Dependencies, Cross-Platform, AI-Powered Insights
"""

import argparse
import gzip
import json
import os
import re
import sys
import threading
import time
from collections import Counter, defaultdict
from datetime import datetime, timedelta
from pathlib import Path

__version__ = "1.0.0"
__author__ = "LogSmith Team"

# ANSI Color Codes
COLORS = {
    "reset": "\033[0m",
    "bold": "\033[1m",
    "dim": "\033[2m",
    "red": "\033[91m",
    "green": "\033[92m",
    "yellow": "\033[93m",
    "blue": "\033[94m",
    "magenta": "\033[95m",
    "cyan": "\033[96m",
    "white": "\033[97m",
    "bg_red": "\033[41m",
    "bg_yellow": "\033[43m",
    "bg_green": "\033[42m",
}

LEVEL_COLORS = {
    "FATAL": COLORS["bg_red"] + COLORS["white"],
    "ERROR": COLORS["red"],
    "WARN": COLORS["yellow"],
    "WARNING": COLORS["yellow"],
    "INFO": COLORS["green"],
    "DEBUG": COLORS["cyan"],
    "TRACE": COLORS["dim"],
}

SEVERITY_ORDER = {"FATAL": 0, "ERROR": 1, "WARN": 2, "WARNING": 2, "INFO": 3, "DEBUG": 4, "TRACE": 5}


class LogEntry:
    """Represents a single parsed log entry."""

    def __init__(self, raw_line, source="stdin", line_number=0):
        self.raw = raw_line
        self.source = source
        self.line_number = line_number
        self.timestamp = None
        self.level = "UNKNOWN"
        self.message = raw_line.strip()
        self.metadata = {}
        self._parse()

    def _parse(self):
        """Parse log line to extract structured data."""
        line = self.raw.strip()
        if not line:
            return

        # Try JSON format first
        if line.startswith("{"):
            try:
                data = json.loads(line)
                self._parse_json(data)
                return
            except json.JSONDecodeError:
                pass

        # Try standard log formats
        self._parse_standard(line)

    def _parse_json(self, data):
        """Parse JSON structured log."""
        self.metadata = {k: v for k, v in data.items() if k not in ("message", "msg", "level", "timestamp", "time")}

        # Extract message
        self.message = data.get("message", data.get("msg", str(data)))

        # Extract level
        level = data.get("level", data.get("severity", "INFO")).upper()
        self.level = level if level in LEVEL_COLORS else "INFO"

        # Extract timestamp
        ts = data.get("timestamp", data.get("time", ""))
        if ts:
            self.timestamp = self._parse_timestamp(str(ts))

    def _parse_standard(self, line):
        """Parse standard text log formats."""
        # Common patterns: [LEVEL], LEVEL:, [YYYY-MM-DD HH:MM:SS] [LEVEL]
        # Try pattern: YYYY-MM-DD HH:MM:SS [LEVEL] message
        match = re.match(
            r"(\d{4}-\d{2}-\d{2}\s+\d{2}:\d{2}:\d{2}(?:\.\d+)?)\s+\[(\w+)\]\s+(.*)",
            line, re.IGNORECASE
        )
        if match:
            self.timestamp = self._parse_timestamp(match.group(1))
            self.level = self._normalize_level(match.group(2))
            self.message = match.group(3)
            self._extract_metadata()
            return

        # Try pattern: [YYYY-MM-DD HH:MM:SS] [LEVEL] message
        match = re.match(
            r"\[(\d{4}-\d{2}-\d{2}[T\s]\d{2}:\d{2}:\d{2}(?:\.\d+)?(?:Z|[+-]\d{2}:?\d{2})?)\]\s*\[(\w+)\]\s*(.*)",
            line, re.IGNORECASE
        )
        if match:
            self.timestamp = self._parse_timestamp(match.group(1))
            self.level = self._normalize_level(match.group(2))
            self.message = match.group(3)
            self._extract_metadata()
            return

        # Try pattern: YYYY-MM-DD HH:MM:SS LEVEL message
        match = re.match(
            r"(\d{4}-\d{2}-\d{2}[T\s]\d{2}:\d{2}:\d{2}(?:\.\d+)?(?:Z|[+-]\d{2}:?\d{2})?)\s+(\w+)\s+(.*)",
            line, re.IGNORECASE
        )
        if match:
            self.timestamp = self._parse_timestamp(match.group(1))
            self.level = self._normalize_level(match.group(2))
            self.message = match.group(3)
            self._extract_metadata()
            return

        # Try pattern: [LEVEL] message
        match = re.match(r"\[(\w+)\]\s+(.*)", line, re.IGNORECASE)
        if match:
            self.level = self._normalize_level(match.group(1))
            self.message = match.group(2)
            self._extract_metadata()
            return

        # Try pattern: LEVEL: message
        match = re.match(r"(\w+):\s+(.*)", line, re.IGNORECASE)
        if match:
            self.level = self._normalize_level(match.group(1))
            self.message = match.group(2)
            self._extract_metadata()
            return

        # Extract additional metadata from message
        self._extract_metadata()

    def _looks_like_timestamp(self, s):
        """Check if string looks like a timestamp."""
        return bool(re.match(r"\d{4}-\d{2}|\d{2}/\w{3}/\d{4}", s))

    def _parse_timestamp(self, ts_str):
        """Parse various timestamp formats."""
        formats = [
            "%Y-%m-%dT%H:%M:%S.%fZ",
            "%Y-%m-%dT%H:%M:%SZ",
            "%Y-%m-%d %H:%M:%S.%f",
            "%Y-%m-%d %H:%M:%S",
            "%Y-%m-%dT%H:%M:%S.%f%z",
            "%Y-%m-%dT%H:%M:%S%z",
            "%d/%b/%Y:%H:%M:%S %z",
        ]
        for fmt in formats:
            try:
                return datetime.strptime(ts_str, fmt)
            except ValueError:
                continue
        # Try ISO format
        try:
            return datetime.fromisoformat(ts_str.replace("Z", "+00:00"))
        except ValueError:
            pass
        return None

    def _normalize_level(self, level):
        """Normalize log level string."""
        level = level.upper()
        mapping = {
            "ERR": "ERROR",
            "WRN": "WARN",
            "WRNG": "WARN",
            "INF": "INFO",
            "DBG": "DEBUG",
            "TRC": "TRACE",
            "FATAL": "FATAL",
            "CRITICAL": "FATAL",
            "CRIT": "FATAL",
        }
        normalized = mapping.get(level, level)
        return normalized if normalized in LEVEL_COLORS else "INFO"

    def _extract_metadata(self):
        """Extract key-value pairs from message."""
        # Extract key=value pairs
        kv_pattern = r"(\w+)=([^\s,]+)"
        for match in re.finditer(kv_pattern, self.message):
            key, value = match.groups()
            if key not in ("level", "timestamp"):
                self.metadata[key] = value

    def colored_line(self, show_source=False, show_line_number=False):
        """Return colored log line."""
        parts = []
        if show_line_number:
            parts.append(f"{COLORS['dim']}{self.line_number:>6}{COLORS['reset']}")
        if show_source:
            parts.append(f"{COLORS['cyan']}{self.source}{COLORS['reset']}")
        if self.timestamp:
            ts_str = self.timestamp.strftime("%Y-%m-%d %H:%M:%S")
            parts.append(f"{COLORS['dim']}{ts_str}{COLORS['reset']}")

        level_color = LEVEL_COLORS.get(self.level, COLORS["white"])
        level_str = f"{level_color}[{self.level:>7}]{COLORS['reset']}"
        parts.append(level_str)

        # Highlight message
        msg = self.message
        parts.append(msg)

        return " ".join(parts)


class LogAnalyzer:
    """Core log analysis engine."""

    def __init__(self):
        self.entries = []
        self.level_counts = Counter()
        self.hourly_distribution = defaultdict(int)
        self.error_patterns = Counter()
        self.top_sources = Counter()
        self.time_range = {"min": None, "max": None}

    def add_entry(self, entry):
        """Add a log entry for analysis."""
        self.entries.append(entry)
        self.level_counts[entry.level] += 1
        self.top_sources[entry.source] += 1

        if entry.timestamp:
            self.hourly_distribution[entry.timestamp.hour] += 1
            if self.time_range["min"] is None or entry.timestamp < self.time_range["min"]:
                self.time_range["min"] = entry.timestamp
            if self.time_range["max"] is None or entry.timestamp > self.time_range["max"]:
                self.time_range["max"] = entry.timestamp

        # Track error patterns
        if entry.level in ("ERROR", "FATAL"):
            # Extract error type
            error_types = [
                r"(\w+Error)",
                r"(\w+Exception)",
                r"failed to (\w+)",
                r"cannot (\w+)",
                r"unable to (\w+)",
            ]
            for pattern in error_types:
                match = re.search(pattern, entry.message, re.IGNORECASE)
                if match:
                    self.error_patterns[match.group(1)] += 1

    def get_summary(self):
        """Generate analysis summary."""
        total = len(self.entries)
        duration = "N/A"
        if self.time_range["min"] and self.time_range["max"]:
            delta = self.time_range["max"] - self.time_range["min"]
            duration = str(delta)

        error_rate = 0
        if total > 0:
            error_count = self.level_counts.get("ERROR", 0) + self.level_counts.get("FATAL", 0)
            error_rate = (error_count / total) * 100

        return {
            "total_lines": total,
            "time_range": duration,
            "level_counts": dict(self.level_counts),
            "error_rate": error_rate,
            "top_errors": self.error_patterns.most_common(10),
            "hourly_peak": max(self.hourly_distribution.items(), key=lambda x: x[1]) if self.hourly_distribution else (0, 0),
        }

    def detect_anomalies(self):
        """Detect anomalies in log patterns."""
        anomalies = []
        total = len(self.entries)
        if total == 0:
            return anomalies

        # Error rate anomaly
        error_count = self.level_counts.get("ERROR", 0) + self.level_counts.get("FATAL", 0)
        error_rate = error_count / total
        if error_rate > 0.1:
            anomalies.append({
                "type": "High Error Rate",
                "severity": "CRITICAL" if error_rate > 0.3 else "WARNING",
                "details": f"Error rate is {error_rate*100:.1f}% ({error_count}/{total})",
                "recommendation": "Review recent deployments or configuration changes",
            })

        # Spike detection in hourly distribution
        if len(self.hourly_distribution) > 1:
            avg = sum(self.hourly_distribution.values()) / len(self.hourly_distribution)
            for hour, count in self.hourly_distribution.items():
                if count > avg * 3:
                    anomalies.append({
                        "type": "Traffic Spike",
                        "severity": "WARNING",
                        "details": f"Hour {hour:02d}:00 has {count} entries (avg: {avg:.0f})",
                        "recommendation": "Check for scheduled jobs or unusual traffic patterns",
                    })

        # Repeated error pattern
        for error, count in self.error_patterns.most_common(3):
            if count > 10:
                anomalies.append({
                    "type": "Recurring Error",
                    "severity": "WARNING",
                    "details": f"'{error}' occurred {count} times",
                    "recommendation": f"Investigate root cause of {error}",
                })

        return anomalies


class LogSmithCLI:
    """Main CLI application."""

    def __init__(self):
        self.analyzer = LogAnalyzer()
        self.filters = {
            "level": None,
            "pattern": None,
            "from_time": None,
            "to_time": None,
            "source": None,
        }

    def print_banner(self):
        """Print application banner."""
        banner = f"""
{COLORS['cyan']}{COLORS['bold']}
  _                           _     _ 
 | |     ___   __ _ ___ _   _| |__ (_)
 | |    / _ \ / _` / __| | | | '_ \| |
 | |___| (_) | (_| \__ \ |_| | | | | |
 |_____|\___/ \__, |___/\__, |_| |_|_|
              |___/     |___/         
{COLORS['reset']}
{COLORS['green']}🔥 LogSmith-CLI v{__version__} - Intelligent Log Analysis Engine{COLORS['reset']}
{COLORS['dim']}   Zero Dependencies | Cross-Platform | AI-Powered Insights{COLORS['reset']}
"""
        print(banner)

    def read_file(self, filepath):
        """Read log file, handle gzip."""
        path = Path(filepath)
        if not path.exists():
            print(f"{COLORS['red']}Error: File not found: {filepath}{COLORS['reset']}")
            return []

        try:
            if filepath.endswith(".gz"):
                with gzip.open(filepath, "rt", encoding="utf-8", errors="replace") as f:
                    return f.readlines()
            else:
                with open(filepath, "r", encoding="utf-8", errors="replace") as f:
                    return f.readlines()
        except Exception as e:
            print(f"{COLORS['red']}Error reading {filepath}: {e}{COLORS['reset']}")
            return []

    def apply_filters(self, entry):
        """Check if entry passes all filters."""
        if self.filters["level"]:
            if entry.level != self.filters["level"] and not (
                self.filters["level"].endswith("+") and
                SEVERITY_ORDER.get(entry.level, 99) <= SEVERITY_ORDER.get(self.filters["level"][:-1], 99)
            ):
                return False

        if self.filters["pattern"]:
            if not re.search(self.filters["pattern"], entry.raw, re.IGNORECASE):
                return False

        if self.filters["from_time"] and entry.timestamp:
            if entry.timestamp < self.filters["from_time"]:
                return False

        if self.filters["to_time"] and entry.timestamp:
            if entry.timestamp > self.filters["to_time"]:
                return False

        if self.filters["source"]:
            if self.filters["source"] not in entry.source:
                return False

        return True

    def process_files(self, files, follow=False):
        """Process log files."""
        for filepath in files:
            lines = self.read_file(filepath)
            for i, line in enumerate(lines, 1):
                entry = LogEntry(line, source=filepath, line_number=i)
                self.analyzer.add_entry(entry)
                if self.apply_filters(entry):
                    print(entry.colored_line(show_source=len(files) > 1, show_line_number=True))

        if follow and files:
            self._follow_files(files)

    def process_stdin(self):
        """Process stdin input."""
        line_number = 0
        try:
            for line in sys.stdin:
                line_number += 1
                entry = LogEntry(line, source="stdin", line_number=line_number)
                self.analyzer.add_entry(entry)
                if self.apply_filters(entry):
                    print(entry.colored_line(show_line_number=True))
        except KeyboardInterrupt:
            pass

    def _follow_files(self, files):
        """Follow files like tail -f."""
        print(f"\n{COLORS['yellow']}👀 Following files... (Ctrl+C to stop){COLORS['reset']}\n")
        file_positions = {}
        for f in files:
            try:
                file_positions[f] = os.path.getsize(f)
            except:
                file_positions[f] = 0

        try:
            while True:
                for filepath in files:
                    try:
                        current_size = os.path.getsize(filepath)
                        if current_size > file_positions[filepath]:
                            with open(filepath, "r", encoding="utf-8", errors="replace") as f:
                                f.seek(file_positions[filepath])
                                new_lines = f.readlines()
                                file_positions[filepath] = current_size
                                for line in new_lines:
                                    entry = LogEntry(line, source=filepath)
                                    self.analyzer.add_entry(entry)
                                    if self.apply_filters(entry):
                                        print(entry.colored_line(show_source=len(files) > 1))
                    except:
                        pass
                time.sleep(0.5)
        except KeyboardInterrupt:
            print(f"\n{COLORS['yellow']}Stopped following.{COLORS['reset']}")

    def print_stats(self):
        """Print analysis statistics."""
        summary = self.analyzer.get_summary()

        print(f"\n{COLORS['bold']}{'='*60}{COLORS['reset']}")
        print(f"{COLORS['cyan']}{COLORS['bold']}📊 Log Analysis Report{COLORS['reset']}")
        print(f"{COLORS['bold']}{'='*60}{COLORS['reset']}")

        print(f"\n{COLORS['bold']}📈 Overview:{COLORS['reset']}")
        print(f"  Total Lines: {COLORS['bold']}{summary['total_lines']}{COLORS['reset']}")
        print(f"  Time Range:  {summary['time_range']}")
        print(f"  Error Rate:  {COLORS['red'] if summary['error_rate'] > 10 else COLORS['green']}{summary['error_rate']:.2f}%{COLORS['reset']}")

        print(f"\n{COLORS['bold']}📋 Level Distribution:{COLORS['reset']}")
        for level in ["FATAL", "ERROR", "WARN", "INFO", "DEBUG", "TRACE"]:
            count = summary['level_counts'].get(level, 0)
            if count > 0:
                color = LEVEL_COLORS.get(level, COLORS["white"])
                bar = "█" * min(count, 50)
                print(f"  {color}[{level:>7}]{COLORS['reset']} {count:>6} {bar}")

        if summary['top_errors']:
            print(f"\n{COLORS['bold']}🔥 Top Error Patterns:{COLORS['reset']}")
            for error, count in summary['top_errors'][:5]:
                print(f"  {COLORS['red']}•{COLORS['reset']} {error}: {count} occurrences")

        if summary['hourly_peak'][1] > 0:
            hour, count = summary['hourly_peak']
            print(f"\n{COLORS['bold']}⏰ Peak Activity:{COLORS['reset']}")
            print(f"  Hour {hour:02d}:00 with {count} entries")

        # Anomalies
        anomalies = self.analyzer.detect_anomalies()
        if anomalies:
            print(f"\n{COLORS['bold']}{COLORS['yellow']}⚠️  Detected Anomalies:{COLORS['reset']}")
            for anomaly in anomalies:
                severity_color = COLORS['red'] if anomaly['severity'] == 'CRITICAL' else COLORS['yellow']
                print(f"\n  {severity_color}[{anomaly['severity']}]{COLORS['reset']} {anomaly['type']}")
                print(f"    Details: {anomaly['details']}")
                print(f"    Recommendation: {COLORS['green']}{anomaly['recommendation']}{COLORS['reset']}")
        else:
            print(f"\n{COLORS['green']}✅ No anomalies detected.{COLORS['reset']}")

        print(f"\n{COLORS['bold']}{'='*60}{COLORS['reset']}")

    def export_json(self, output_file):
        """Export analysis results to JSON."""
        summary = self.analyzer.get_summary()
        anomalies = self.analyzer.detect_anomalies()

        result = {
            "metadata": {
                "tool": "LogSmith-CLI",
                "version": __version__,
                "generated_at": datetime.now().isoformat(),
            },
            "summary": summary,
            "anomalies": anomalies,
            "entries": [
                {
                    "line_number": e.line_number,
                    "source": e.source,
                    "timestamp": e.timestamp.isoformat() if e.timestamp else None,
                    "level": e.level,
                    "message": e.message,
                    "metadata": e.metadata,
                }
                for e in self.analyzer.entries[:1000]  # Limit to first 1000
            ],
        }

        with open(output_file, "w", encoding="utf-8") as f:
            json.dump(result, f, indent=2, ensure_ascii=False)
        print(f"{COLORS['green']}✅ Report exported to: {output_file}{COLORS['reset']}")

    def run(self):
        """Main entry point."""
        parser = argparse.ArgumentParser(
            description="🔥 LogSmith-CLI - Intelligent Log Analysis & Anomaly Detection Engine",
            formatter_class=argparse.RawDescriptionHelpFormatter,
            epilog="""
Examples:
  %(prog)s app.log                          # Analyze log file
  %(prog)s *.log --level ERROR              # Show only errors
  %(prog)s app.log --pattern "timeout"      # Search for pattern
  %(prog)s app.log --stats                  # Show statistics only
  %(prog)s app.log --follow                 # Follow file changes
  %(prog)s app.log --export report.json     # Export to JSON
  cat app.log | %(prog)s                    # Pipe from stdin
  kubectl logs pod | %(prog)s --level WARN+ # Pipe with filter
            """
        )

        parser.add_argument("files", nargs="*", help="Log files to analyze")
        parser.add_argument("-l", "--level", help="Filter by level (e.g., ERROR, WARN+)")
        parser.add_argument("-p", "--pattern", help="Regex pattern to search")
        parser.add_argument("--from", dest="from_time", help="Start time (YYYY-MM-DD HH:MM:SS)")
        parser.add_argument("--to", dest="to_time", help="End time (YYYY-MM-DD HH:MM:SS)")
        parser.add_argument("-s", "--stats", action="store_true", help="Show statistics only")
        parser.add_argument("-f", "--follow", action="store_true", help="Follow file changes")
        parser.add_argument("-e", "--export", dest="export_file", help="Export results to JSON file")
        parser.add_argument("-n", "--lines", type=int, default=0, help="Limit output to N lines")
        parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
        parser.add_argument("--no-color", action="store_true", help="Disable colored output")

        args = parser.parse_args()

        if args.no_color:
            global COLORS, LEVEL_COLORS
            COLORS = {k: "" for k in COLORS}
            LEVEL_COLORS = {k: "" for k in LEVEL_COLORS}

        # Setup filters
        self.filters["level"] = args.level.upper() if args.level else None
        self.filters["pattern"] = args.pattern
        if args.from_time:
            self.filters["from_time"] = datetime.strptime(args.from_time, "%Y-%m-%d %H:%M:%S")
        if args.to_time:
            self.filters["to_time"] = datetime.strptime(args.to_time, "%Y-%m-%d %H:%M:%S")

        if not args.stats:
            self.print_banner()

        # Process input
        if args.files:
            self.process_files(args.files, follow=args.follow)
        elif not sys.stdin.isatty():
            self.process_stdin()
        else:
            if not args.stats:
                parser.print_help()
            return

        # Output results
        if args.stats or not sys.stdin.isatty() or args.files:
            self.print_stats()

        if args.export_file:
            self.export_json(args.export_file)


def main():
    """Entry point."""
    try:
        cli = LogSmithCLI()
        cli.run()
    except KeyboardInterrupt:
        print(f"\n{COLORS['yellow']}Interrupted by user.{COLORS['reset']}")
        sys.exit(0)
    except Exception as e:
        print(f"\n{COLORS['red']}Error: {e}{COLORS['reset']}")
        sys.exit(1)


if __name__ == "__main__":
    main()
