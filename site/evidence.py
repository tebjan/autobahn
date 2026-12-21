"""Consolidated public charts from the private first-party measurement archive."""

import json
import os
import re
from html import escape
from pathlib import Path


DEVICE_NAMES = {
    "GeForce RTX 5090 Laptop GPU": ("RTX 5090 Laptop", "rtx-5090-laptop", "24 GB. Laptop GPU limited to 175 W in our tests."),
    "RTX PRO 6000 Blackwell Server Edition": ("RTX PRO 6000 · 300W VM", "rtx-pro-6000-blackwell-server", "96 GB. Measured in a virtual machine with a 300W GPU power limit."),
}
def slug(value):
    return re.sub(r"[^a-z0-9]+", "-", value.lower()).strip("-")


def device_info(device):
    return DEVICE_NAMES.get(device, (device.replace("NVIDIA ", "").replace("GeForce ", "").removesuffix(" GPU"), slug(device), ""))


def model_path(model):
    return f"models/{slug(model)}/"


def device_path(device):
    return f"hardware/{device_info(device)[1]}/"


def pair_path(model, device):
    return f"benchmarks/{slug(model)}-{device_info(device)[1]}/"


def link(path, label):
    return f'<a href="/autobahn/{escape(path, quote=True)}">{escape(label)}</a>'



def current_measurements(runs):
    """Use one latest recorded long-document solo row per model and device."""
    eligible = []
    for run in runs:
        if run["kind"] != "throughput" or run["cache"] != "cold":
            continue
        for row in run["rows"]:
            if row["workload"] != "Text generation" or row.get("band") != "16K" or row["concurrency"] != 1:
                continue
            if (row.get("output_tokens") or 0) < 512:
                continue
            if not isinstance(row.get("decode_tps"), (int, float)) or row["decode_tps"] <= 0:
                continue
            eligible.append((run, row))
    latest_date = max((run["date"] for run, _ in eligible), default="")
    selected = {}
    for run, row in eligible:
        if run["date"] != latest_date:
            continue
        key = (run["model"], run["device"])
        if key not in selected or run["id"] > selected[key][0]["id"]:
            selected[key] = (run, row)
    return list(selected.values())


def chart(title, unit, entries, *, maximum=None):
    """One shared zero-based scale for the observations of a single metric."""
    if not entries:
        return ""
    maximum = maximum or max(value for _, value, _, _, _ in entries)
    bars = []
    for label, value, detail, path, display in entries:
        secondary = f'<small>{escape(detail)}</small>' if detail else ""
        content = f'<span class="bar-label">{escape(label)}{secondary}</span><meter min="0" max="{maximum}" value="{value}" aria-hidden="true"></meter><strong class="bar-value">{escape(display)}</strong>'
        if path:
            href = path if path.startswith(("https://", "http://")) else "/autobahn/" + path
            bars.append(f'<a class="bar-row" href="{escape(href, quote=True)}">{content}</a>')
        else:
            bars.append(f'<div class="bar-row">{content}</div>')
    return f'<section class="bar-chart"><header><h2>{escape(title)}</h2><span>{escape(unit)}</span></header>{"".join(bars)}</section>'


def measurement_summary(metrics):
    if not metrics:
        return ""
    return '<dl class="measurement-summary">' + "".join(
        f'<div><dt>{escape(label)}</dt><dd>{escape(value)}</dd></div>' for label, value in metrics
    ) + '</dl>'


def measurement_chart(runs, *, overview=False, device_context=False):
    selected = current_measurements(runs)
    if len(selected) == 1:
        _, row = selected[0]
        metrics = []
        for label, field in (
            ("Answer generation", "decode_tps"),
            ("Prompt processing", "prefill_tps"),
        ):
            value = row.get(field)
            if isinstance(value, (int, float)) and value > 0 and not (field == "prefill_tps" and row.get("prefill_public") is False):
                metrics.append((label, f'{value:,.1f} tokens/s'))
        total, correct = row.get("quality_questions"), row.get("quality_correct")
        if total and correct is not None:
            metrics.append(("GSM8K", f"{100 * correct / total:.1f}% accuracy"))
        return measurement_summary(metrics)
    specs = [
        ("Answer generation with long documents", "tokens/s", "decode_tps"),
        ("Prompt processing with long documents", "tokens/s", "prefill_tps"),
    ]
    charts = []
    for title, unit, metric in specs:
        entries = []
        for run, row in selected:
            value = row.get(metric)
            if not isinstance(value, (int, float)) or value <= 0 or (metric == "prefill_tps" and row.get("prefill_public") is False):
                continue
            label = run["model"] if overview else device_info(run["device"])[0]
            detail = device_info(run["device"])[0] if overview and not device_context else ""
            path = pair_path(run["model"], run["device"]) if overview else ""
            entries.append((label, value, detail, path, f'{value:,.1f}'))
        entries.sort(key=lambda entry: entry[1], reverse=True)
        charts.append(chart(title, unit, entries))
    return "".join(charts)


def quality_chart(runs, *, include_model):
    measurements = current_measurements(runs)
    if len(measurements) == 1:
        return ""
    # One latest quality result per configuration and sample size, with a separate
    # percentage scale. A repeated score attached to a speed cell is not a new test.
    selected = {}
    for run in runs:
        for row in run["rows"]:
            if run["kind"] == "throughput" and row.get("band") == "16K" and row["concurrency"] == 1 and row.get("quality_questions") and row.get("quality_correct") is not None:
                key = (run["model"], run["device"])
                if key not in selected or (run["date"], run["id"]) > (selected[key][0]["date"], selected[key][0]["id"]):
                    selected[key] = (run, row)
    entries = []
    for _, (run, row) in sorted(selected.items()):
        correct, total = row["quality_correct"], row["quality_questions"]
        label = run["model"] if include_model else "GSM8K"
        detail = device_info(run["device"])[0]
        entries.append((label, 100 * correct / total, detail, pair_path(run["model"], run["device"]) if include_model else "", f'{100 * correct / total:.1f}%'))
    entries.sort(key=lambda entry: entry[1], reverse=True)
    if len(entries) == 1:
        return measurement_summary([("GSM8K", entries[0][4] + " accuracy")])
    return chart("GSM8K", "accuracy", entries, maximum=100)


def directory(entries):
    rows = []
    for path, name, detail in entries:
        secondary = f'<span>{escape(detail)}</span>' if detail else ""
        rows.append(f'<a href="/autobahn/{escape(path, quote=True)}"><strong>{escape(name)}</strong>{secondary}</a>')
    return '<div class="evidence-directory">' + "".join(rows) + '</div>'


def contribution(button):
    return f'<section class="contribute"><h2>Benchmark your computer</h2><p>Community benchmarks help Autobahn improve performance for you and everyone with similar hardware.</p>{button("get/", "Benchmark my machine", secondary=True)}</section>'


def schema(base, entries):
    return [{"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": index, "name": name, "url": base + path} for index, (path, name, _) in enumerate(entries, 1)]}]


def reference_charts(rows):
    """Show attributed solo document measurements separately from Autobahn results."""
    selected = {}
    for row in rows:
        if (row.get("prompt_tokens") or 0) < 4000 or row.get("concurrency") != 1:
            continue
        if not isinstance(row.get("decode_tps"), (int, float)) or row["decode_tps"] <= 0 or not row.get("source_url"):
            continue
        device = row["hw_gpu"]
        if device not in selected or (row.get("source_date") or "") > (selected[device].get("source_date") or ""):
            selected[device] = row
    documents, extended = [], []
    for device, row in sorted(selected.items()):
        detail = "Published by " + (row.get("source_author") or "the source")
        entries = documents if row["prompt_tokens"] <= 16384 else extended
        entries.append((device, row["decode_tps"], detail, row["source_url"], f'{row["decode_tps"]:,.1f}'))
    return (chart("Published Inkling results · documents", "reported tokens/s", documents)
            + chart("Published Inkling results · extended documents", "reported tokens/s", extended))


def render(page, intro, button, base):
    source = Path(os.environ["AUTOBAHN_WEBSITE_DATA_DIR"]) / "official-measurements.json"
    runs = [run for run in json.loads(source.read_text(encoding="utf-8"))["runs"] if run["engine"] == "Autobahn"]
    for run in runs:
        if run["model"] == "Qwen3.8-27B Swift":
            run["model"] = "Qwen3.8 27B"
    latest_dates = {(run["model"], run["device"]): run["date"] for run, _ in current_measurements(runs)}
    runs = [run for run in runs if run["date"] == latest_dates.get((run["model"], run["device"]))]
    models = sorted({run["model"] for run in runs})
    devices = sorted({run["device"] for run in runs})
    pairs = sorted({(run["model"], run["device"]) for run in runs})
    pair_entries = [(pair_path(model, device), model, device_info(device)[0]) for model, device in pairs]
    model_entries = [(model_path(model), model, "") for model in models]
    device_entries = [(device_path(device), device_info(device)[0], device_info(device)[2]) for device in devices]

    method = f'<p class="evidence-method">{link("benchmarks/method/", "Measurement method")}</p>'
    body = intro("Local AI benchmarks", "") + f'<section class="section evidence-section">{contribution(button)}{measurement_chart(runs, overview=True)}{quality_chart(runs, include_model=True)}{method}<h2>Measurements by model and graphics card</h2>{directory(pair_entries)}</section>'
    page("benchmarks/", "Local AI benchmarks: model speed, prompt processing and quality | Autobahn", "Measured local AI answer generation, prompt processing and quality by model and hardware.", body, schema=schema(base, pair_entries))

    body = intro("Local AI models", "Autobahn selects models for the quality of their answers, response speed and the memory available on your computer. It continuously improves the selection and setup.") + f'<section class="section evidence-section">{directory(model_entries)}{measurement_chart(runs, overview=True)}{quality_chart(runs, include_model=True)}{method}</section>'
    page("models/", "Local AI models: speed and quality comparisons | Autobahn", "Explore local AI model performance, answer quality and generation speed measured by Autobahn.", body, schema=schema(base, model_entries))

    body = intro("Local AI on your computer", "Autobahn detects your hardware and finds suitable AI. It installs models, manages memory and keeps improving performance automatically on Windows, macOS and Linux.") + f'<section class="section evidence-section"><h2>Graphics card measurements</h2>{directory(device_entries)}{method}</section>'
    page("hardware/", "Local AI hardware: graphics cards and model performance | Autobahn", "Autobahn detects hardware and optimizes local AI automatically. Explore measured GPU and model performance.", body, schema=schema(base, device_entries))

    for model in models:
        selected = [run for run in runs if run["model"] == model]
        entries = [(pair_path(model, device), device_info(device)[0], "") for m, device in pairs if m == model]
        body = intro(model, "") + f'<section class="section evidence-section">{directory(entries)}{measurement_chart(selected)}{quality_chart(selected, include_model=True)}{method}</section>'
        if model == "Inkling 2 Mini":
            reference = source.with_name("reference-inkling.json")
            if reference.is_file():
                references = json.loads(reference.read_text(encoding="utf-8"))["rows"]
                published = reference_charts(references)
                if published:
                    body += f'<section class="section evidence-section"><p>These independent reports use different engines and settings. Each measurement links to its publisher.</p>{published}</section>'
        page(model_path(model), f"{model} local AI performance | Autobahn", f"{model} local AI generation speed, prompt processing, quality and hardware performance.", body, article=True, schema=schema(base, entries))

    for device in devices:
        selected = [run for run in runs if run["device"] == device]
        name, _, note = device_info(device)
        entries = [(pair_path(model, device), model, "") for model, d in pairs if d == device]
        body = intro(name, note) + f'<section class="section evidence-section">{measurement_chart(selected, overview=True, device_context=True)}{quality_chart(selected, include_model=True)}<h2>Models</h2>{directory(entries)}{method}</section>'
        page(device_path(device), f"{device} local AI benchmarks | Autobahn", f"Measured local AI performance on {device}. {note} Model speed, prompt processing and quality.", body, article=True, schema=schema(base, entries))

    for model, device in pairs:
        selected = [run for run in runs if run["model"] == model and run["device"] == device]
        name, _, note = device_info(device)
        body = intro(model, name) + f'<section class="section evidence-section">{measurement_chart(selected)}{quality_chart(selected, include_model=False)}<p>{escape(note)}</p>{method}</section>'
        page(pair_path(model, device), f"{model} on {device}: local AI benchmark | Autobahn", f"{model} on {device}. {note} Answer generation, prompt processing and quality measurements.", body, article=True, breadcrumbs=[("benchmarks/", "Benchmarks"), (model_path(model), model)])
