"""ARA 1882 Hospital Transport Planner — domain core (stdlib only).

Leave-by time = appointment - travel - preparation - mobility buffer
(walk 10, wheelchair 20, stretcher 30 minutes). Vehicle by mobility:
walk -> standard car, wheelchair -> accessible van, stretcher -> ambulance.
A conflict is two pickups of the same vehicle type within 20 minutes.
"""
import json

BUFFERS = {"walk": 10, "wheelchair": 20, "stretcher": 30}
VEHICLES = {"walk": "standard car", "wheelchair": "accessible van",
             "stretcher": "ambulance"}
STATUS = {"walk": "good", "wheelchair": "warn", "stretcher": "bad"}

DEMO_INPUT = json.loads('{"appointments": [{"code": "P-101", "time": "09:30", "travel_min": 35, "prep_min": 20, "mobility": "wheelchair", "companion": true, "zone": "North"}, {"code": "P-102", "time": "10:00", "travel_min": 25, "prep_min": 15, "mobility": "walk", "companion": false, "zone": "Central"}, {"code": "P-103", "time": "08:45", "travel_min": 50, "prep_min": 30, "mobility": "stretcher", "companion": true, "zone": "South"}, {"code": "P-104", "time": "11:15", "travel_min": 40, "prep_min": 20, "mobility": "wheelchair", "companion": false, "zone": "East"}, {"code": "P-105", "time": "09:45", "travel_min": 30, "prep_min": 15, "mobility": "walk", "companion": true, "zone": "Central"}]}')


def _minutes(hhmm):
    parts = str(hhmm).split(":")
    if len(parts) != 2:
        raise ValueError(f"bad time {hhmm!r}")
    return int(parts[0]) * 60 + int(parts[1])


def _hhmm(minutes):
    return f"{minutes // 60:02d}:{minutes % 60:02d}"


def analyze(payload):
    appointments = payload.get("appointments") or []
    if not appointments:
        raise ValueError("no appointments provided")
    planned = []
    for appt in appointments:
        mobility = appt["mobility"]
        if mobility not in BUFFERS:
            raise ValueError(f"unknown mobility {mobility!r}")
        lead = int(appt["travel_min"]) + int(appt["prep_min"]) + BUFFERS[mobility]
        leave = _minutes(appt["time"]) - lead
        planned.append({
            "code": appt["code"], "time": appt["time"], "leave": leave,
            "lead": lead, "vehicle": VEHICLES[mobility], "mobility": mobility,
            "companion": bool(appt.get("companion")), "zone": appt.get("zone", ""),
        })
    planned.sort(key=lambda p: p["leave"])
    conflicts = []
    for i, p in enumerate(planned):
        for q in planned[i + 1:]:
            if p["vehicle"] == q["vehicle"] and q["leave"] - p["leave"] <= 20:
                conflicts.append(f"{p['code']}/{q['code']} ({p['vehicle']})")
    rows = [{
        "label": p["code"] + " · " + _hhmm(p["leave"]),
        "value": p["lead"],
        "status": STATUS[p["mobility"]],
        "detail": (f"leave {_hhmm(p['leave'])} for {p['time']} appointment, "
                   f"{p['vehicle']}, zone {p['zone']}, "
                   f"{'with companion' if p['companion'] else 'no companion'}"),
    } for p in planned]
    companions = sum(1 for p in planned if p["companion"])
    special = sum(1 for p in planned if p["mobility"] != "walk")
    summary = (f"{len(planned)} appointments · earliest leave {_hhmm(planned[0]['leave'])} "
               f"({planned[0]['code']}) · {special} special vehicles · "
               f"{companions} with companion · conflicts: "
               f"{', '.join(conflicts) if conflicts else 'none'}")
    return {"agent": "ara1882", "rows": rows, "summary": summary,
             "appointments": len(planned), "conflicts": conflicts,
             "companions": companions, "special_vehicles": special,
             "earliest_leave": _hhmm(planned[0]["leave"])}


def demo_result():
    return analyze(DEMO_INPUT)


def demo_text():
    res = demo_result()
    lines = ["ARA 1882 — Hospital Transport Planner (demo, 2026-12-18)"]
    for r in res["rows"]:
        lines.append(f"- {r['label']:<16} lead {r['value']:>4} min  {r['status']:<5} {r['detail']}")
    lines.append(res["summary"])
    return "\n".join(lines) + "\n"


def grafico_svg():
    res = demo_result()
    peak = max(abs(r["value"]) for r in res["rows"]) or 1
    height = 90 + len(res["rows"]) * 44
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 {height}" font-family="sans-serif">',
           f'<rect width="900" height="{height}" fill="#0b1220"/>',
           '<text x="36" y="42" font-size="24" font-weight="bold" fill="#f8fafc">ARA 1882 — Hospital Transport Planner</text>']
    for i, r in enumerate(res["rows"]):
        y = 70 + i * 44
        width = round(abs(r["value"]) / peak * 480)
        out.append(f'<text x="36" y="{y + 18}" font-size="16" fill="#e2e8f0">{r["label"]}</text>')
        out.append(f'<rect x="300" y="{y}" width="{width}" height="24" rx="8" fill="#f9a8d4"/>')
        out.append(f'<text x="{312 + width}" y="{y + 18}" font-size="16" fill="#f9a8d4">{r["value"]}</text>')
    out.append("</svg>")
    return "\n".join(out) + "\n"
