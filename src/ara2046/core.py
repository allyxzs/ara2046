"""Pure scoring core for ARA 2046 Robot Ethics Scenario Lab (stdlib only)."""
AGENT = "ara2046"
PORT = 20460
VERSION = "1.0.0"
METRICS = [('benefit', 0.3, False), ('harm', 0.3, True), ('fairness', 0.2, False), ('transparency', 0.2, False)]  # (key, weight, invert)
DEMO = [{'name': 'Triage Assistant', 'benefit': 86, 'harm': 38, 'fairness': 74, 'transparency': 81}, {'name': 'Care Companion', 'benefit': 79, 'harm': 29, 'fairness': 88, 'transparency': 69}, {'name': 'Security Patrol', 'benefit': 63, 'harm': 57, 'fairness': 52, 'transparency': 44}, {'name': 'Hiring Screener', 'benefit': 58, 'harm': 49, 'fairness': 41, 'transparency': 36}, {'name': 'Rescue Drone', 'benefit': 94, 'harm': 33, 'fairness': 82, 'transparency': 77}, {'name': 'Classroom Tutor', 'benefit': 83, 'harm': 21, 'fairness': 91, 'transparency': 85}]


def band_of(score):
    return "excellent" if score >= 80 else "good" if score >= 65 else "watch" if score >= 50 else "critical"


def score_item(item):
    if not isinstance(item, dict) or not str(item.get("name", "")).strip():
        raise ValueError("item.name is required")
    total, metrics, flags = 0.0, {}, []
    for key, weight, invert in METRICS:
        try:
            raw = float(item[key])
        except (KeyError, TypeError, ValueError):
            raise ValueError(f"metric {key} must be a number 0-100")
        if not 0 <= raw <= 100:
            raise ValueError(f"metric {key} must be 0-100")
        metrics[key] = int(raw) if raw == int(raw) else raw
        eff = 100 - raw if invert else raw
        total += weight * eff
        if eff < 40:
            flags.append(key)
    score = round(total + 1e-9, 1)
    return {"name": item["name"], "score": score, "band": band_of(score),
            "level": min(5, int(score // 20)), "flags": flags, "metrics": metrics}


def analyze(data):
    items = data if isinstance(data, list) else (data or {}).get("items")
    if not isinstance(items, list) or not items:
        raise ValueError("expected {'items': [...]} with at least one item")
    scored = [score_item(it) for it in items]
    average = round(sum(s["score"] for s in scored) / len(scored) + 1e-9, 1)
    ordered = sorted(scored, key=lambda s: -s["score"])
    recs = []
    if any(s["band"] == "critical" for s in scored):
        recs.append("rec_critical")
    if any(s["flags"] for s in scored):
        recs.append("rec_flags")
    recs.append("rec_routine" if average >= 80 else "rec_improve")
    return {"agent": AGENT, "items": scored,
            "summary": {"count": len(scored), "average": average, "best": ordered[0]["name"],
                        "worst": ordered[-1]["name"],
                        "flagged": sum(1 for s in scored if s["flags"])},
            "recommendations": recs}


def demo_result():
    return analyze({"items": DEMO})


def grafico_svg():
    result = demo_result()
    rows = []
    for i, it in enumerate(result["items"]):
        y, w = 56 + i * 44, round(it["score"] * 4.4)
        rows.append(
            f'<text x="24" y="{y + 16}" font-size="15" fill="#e5ebf5">{it["name"]}</text>'
            f'<rect x="230" y="{y}" width="440" height="20" rx="6" fill="#1c2436"/>'
            f'<rect x="230" y="{y}" width="{w}" height="20" rx="6" fill="#a3e635"/>'
            f'<text x="682" y="{y + 16}" font-size="15" font-weight="bold" fill="#a3e635">{it["score"]:.1f}</text>')
    height = 76 + len(result["items"]) * 44
    return ("<svg xmlns=\"http://www.w3.org/2000/svg\" width=\"760\" "
            f'height="{height}" viewBox="0 0 760 {height}">\n'
            f'<rect width="760" height="{height}" fill="#07090f"/>\n'
            f'<text x="24" y="34" font-size="20" font-weight="bold" fill="#f3f6fb">ARA 2046 · Robot Ethics Scenario Lab — demo scores</text>\n'
            + "\n".join(rows) + "\n</svg>\n")
