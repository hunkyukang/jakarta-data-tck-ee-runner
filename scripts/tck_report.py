#!/usr/bin/env python3
"""Compare local Surefire reports across the Jakarta Data TCK runners."""

import argparse
import csv
import io
import sys
from html import escape
from pathlib import Path
from xml.etree import ElementTree

PROVIDERS = {
    "liberty": "Open Liberty",
    "glassfish": "GlassFish",
    "wildfly": "WildFly",
}
FIELDS = ("pass", "fail", "error", "skip")


def read_report(path, *, include_cases=False):
    try:
        suite = ElementTree.parse(path).getroot()
        name = suite.get("name")
        if suite.tag != "testsuite" or not name:
            raise ValueError("expected a named Surefire testsuite")
        total = int(suite.attrib["tests"])
        failed, errors, skipped = (
            int(suite.get(field, "0")) for field in ("failures", "errors", "skipped")
        )
        passed = total - failed - errors - skipped
        counts = (passed, failed, errors, skipped)
        if min(counts) < 0:
            raise ValueError("invalid test counts")
        return (name, counts, suite) if include_cases else (name, counts)
    except (ElementTree.ParseError, KeyError, OSError, ValueError) as exc:
        raise ValueError(f"{path}: {exc}") from exc


def load_reports(root):
    reports = {}
    for provider in PROVIDERS:
        folder = root / "runners" / f"runner-{provider}" / "target" / "surefire-reports"
        for path in sorted(folder.glob("TEST-*.xml")):
            name, counts = read_report(path)
            by_provider = reports.setdefault(name, {})
            previous = by_provider.get(provider, (0, 0, 0, 0))
            by_provider[provider] = tuple(a + b for a, b in zip(previous, counts))
    return reports


def status(counts):
    observed = {count for count in counts if count is not None}
    different = len(observed) > 1
    if None in counts:
        return "Different; missing data" if different else "Missing data"
    return "Different" if different else "Same"


def comparison_rows(reports):
    for name, by_provider in sorted(reports.items()):
        counts = [by_provider.get(provider) for provider in PROVIDERS]
        yield name, counts, status(counts)


def render_csv(reports):
    output = io.StringIO()
    writer = csv.writer(output, lineterminator="\n")
    writer.writerow([
        "Test class",
        *(f"{provider} {field}" for provider in PROVIDERS.values() for field in FIELDS),
        "Comparison",
    ])
    for name, counts, comparison in comparison_rows(reports):
        values = [v for count in counts for v in (count if count is not None else ("",) * 4)]
        writer.writerow([name, *values, comparison])
    return output.getvalue()


def render_markdown(reports):
    lines = [
        "# Jakarta Data TCK comparison",
        "",
        "Counts are pass / fail / error / skip. A dash means no report for that class.",
        "",
        "| Test class | " + " | ".join(PROVIDERS.values()) + " | Comparison |",
        "| --- | " + " | ".join(["---:"] * len(PROVIDERS)) + " | --- |",
    ]
    for name, counts, comparison in comparison_rows(reports):
        values = [" / ".join(map(str, count)) if count is not None else "—" for count in counts]
        label = f"**{comparison}**" if comparison.startswith("Different") else comparison
        safe_name = escape(name).replace("|", "&#124;").replace("\n", " ")
        lines.append("| " + " | ".join([safe_name, *values, label]) + " |")
    return "\n".join(lines) + "\n"


def load_case_reports(root):
    reports = {}
    incomplete = set()
    for provider in PROVIDERS:
        folder = root / "runners" / f"runner-{provider}" / "target" / "surefire-reports"
        for path in sorted(folder.glob("TEST-*.xml")):
            suite_name, counts, suite = read_report(path, include_cases=True)
            cases = suite.findall("testcase")
            by_case = reports.setdefault(suite_name, {})
            observed = [0, 0, 0, 0]
            for case in cases:
                name = case.get("name")
                if not name:
                    incomplete.add((suite_name, provider))
                    continue
                identity = (case.get("classname") or suite_name, name)
                outcomes = [label for tag, label in (("failure", "fail"),
                            ("error", "error"), ("skipped", "skip"))
                            if case.find(tag) is not None]
                outcome = outcomes[0] if len(outcomes) == 1 else "pass" if not outcomes else "ambiguous"
                if outcome in FIELDS:
                    observed[FIELDS.index(outcome)] += 1
                values = by_case.setdefault(identity, {})
                values[provider] = "ambiguous" if provider in values else outcome
            if tuple(observed) != counts:
                incomplete.add((suite_name, provider))
    return reports, incomplete


def case_rows(reports, incomplete):
    for suite, cases in sorted(reports.items()):
        suite_incomplete = any((suite, p) in incomplete for p in PROVIDERS)
        for (classname, name), outcomes in sorted(cases.items()):
            values = [outcomes.get(p, "incomplete" if (suite, p) in incomplete else "missing")
                      for p in PROVIDERS]
            yield suite, classname, name, values, case_status(values, suite_incomplete=suite_incomplete)
        if suite_incomplete:
            values = ["incomplete" if (suite, p) in incomplete else "—" for p in PROVIDERS]
            yield suite, "", "", values, "Incomplete data"


def case_status(values, *, suite_incomplete=False):
    observed = set(values) & set(FIELDS)
    notes = []
    if len(observed) > 1:
        notes.append("Different")
    for value, label in (("ambiguous", "Ambiguous data"), ("incomplete", "Incomplete data"),
                         ("missing", "Missing data")):
        if value in values or (value == "incomplete" and suite_incomplete):
            notes.append(label)
    return "; ".join(notes) or "Same"


def render_cases(reports, incomplete, format):
    headers = ["Suite", "Test class", "Test case", *PROVIDERS.values(), "Comparison"]
    rows = ([suite, classname, name, *values, comparison]
            for suite, classname, name, values, comparison in case_rows(reports, incomplete))
    if format == "csv":
        output = io.StringIO()
        writer = csv.writer(output, lineterminator="\n")
        writer.writerow(headers)
        for row in rows:
            writer.writerow(["'" + value if value.lstrip().startswith(("=", "+", "-", "@"))
                             or value.startswith(("\t", "\r", "\n")) else value for value in row])
        return output.getvalue()
    lines = ["# Jakarta Data TCK case comparison", "",
             "Missing means no matching case; incomplete means case details are insufficient.",
             "Incomplete suite counts qualify all affected comparisons; displayed outcomes are observed details.",
             "Blank case names mark suites with incomplete details.", "",
             "| " + " | ".join(headers) + " |",
             "| " + " | ".join(["---"] * len(headers)) + " |"]
    for row in rows:
        cells = [escape(v).replace("|", "&#124;").replace("\n", " ").replace("\r", " ")
                 for v in row]
        if row[-1].startswith("Different"):
            cells[-1] = f"**{cells[-1]}**"
        lines.append("| " + " | ".join(cells) + " |")
    return "\n".join(lines) + "\n"


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1],
                        help="repository root containing runners/ (default: this checkout)")
    parser.add_argument("--format", choices=("markdown", "csv"), default="markdown")
    parser.add_argument("--view", choices=("class", "case"), default="class")
    args = parser.parse_args(argv)
    try:
        if args.view == "case":
            reports, incomplete = load_case_reports(args.root)
            if reports:
                if not any(reports.values()) and not incomplete:
                    raise ValueError("No test cases in Surefire reports; use --view class for counts")
                print(render_cases(reports, incomplete, args.format), end="")
                return 0
        else:
            reports = load_reports(args.root)
        if not reports:
            raise ValueError(f"No Surefire reports under {args.root / 'runners'}")
    except ValueError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2
    print((render_csv if args.format == "csv" else render_markdown)(reports), end="")
    return 0


if __name__ == "__main__":
    sys.exit(main())
