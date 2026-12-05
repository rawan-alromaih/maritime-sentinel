"""ب2: معايرة السيناريوهات من الهجمات الحقيقية (Crime at Sea, 1993-2020).
المصدر: Benden et al. 2021, JOHD, doi:10.5334/johd.39 - البيانات: github.com/newzealandpaul/Maritime-Pirate-Attacks
التشغيل: python b2_analysis.py data/pirate_attacks.csv
"""
import sys, json, re
import pandas as pd

df = pd.read_csv(sys.argv[1] if len(sys.argv) > 1 else "pirate_attacks.csv")
N = len(df)

# 1) حالة السفينة: نوحد الكتابة ونجمع الحالات المتشابهة
status_map = {"steaming": "Underway", "underway": "Underway", "drifting": "Underway",
              "anchored": "Anchored", "stationary": "Anchored",
              "berthed": "Berthed", "moored": "Berthed"}
st = df["vessel_status"].str.strip().str.lower().map(status_map)
known = st.dropna()
status = (known.value_counts(normalize=True) * 100).round(1)

# 2) ساعة الهجوم (الوقت متوفر في جزء من السجلات فقط، وبعضه محلي وبعضه UTC)
def hour(t):
    if not isinstance(t, str): return None
    m = re.match(r"\s*(\d{1,2}):?(\d{2})", t)
    if not m: return None
    h = int(m.group(1))
    return h if 0 <= h <= 23 else None
hrs = df["time"].map(hour).dropna().astype(int)
night = ((hrs >= 18) | (hrs < 6)).mean() * 100
bins = pd.cut(hrs, [-1, 5, 11, 17, 23], labels=["00-06", "06-12", "12-18", "18-24"])
hour_dist = (bins.value_counts(normalize=True).sort_index() * 100).round(1)

# 3) نوع السفينة المستهدفة (نجمع الأنواع في مجموعات)
def group(v):
    if not isinstance(v, str): return None
    v = v.lower()
    if "tanker" in v or "lpg" in v or "lng" in v: return "Tanker"
    if "bulk" in v: return "Bulk carrier"
    if "container" in v: return "Container"
    if "cargo" in v or "ro-ro" in v or "vehicle" in v: return "General / other cargo"
    if "tug" in v or "supply" in v or "offshore" in v: return "Tug / offshore"
    if "fishing" in v: return "Fishing vessel"
    return "Other"
vt = df["vessel_type"].map(group).dropna()
types = (vt.value_counts(normalize=True) * 100).round(1)

# إضافي: نوع الهجوم حسب الحالة، والبعد عن الساحل للسفن الماشية
atk = df["attack_type"].str.strip().replace({"Boarding": "Boarded"})
atk_by_status = (pd.crosstab(st, atk, normalize="index") * 100).round(1)[["Attempted", "Boarded", "Hijacked"]]
shore_underway = df.loc[st == "Underway", "shore_distance"].describe(percentiles=[.5, .75, .9]).round(1)

out = {
    "source": "Crime at Sea (IMB data 1993-2020), Benden et al. 2021, doi:10.5334/johd.39",
    "attacks_total": N,
    "vessel_status": {"known_records": int(len(known)), "pct": status.to_dict()},
    "hour_of_day": {"known_records": int(len(hrs)), "pct_by_6h": hour_dist.to_dict(),
                    "night_pct_18_to_06": round(night, 1),
                    "note": "time is missing in most records and mixes local time and UTC"},
    "vessel_type": {"known_records": int(len(vt)), "pct": types.to_dict()},
    "attack_type_by_status_pct": atk_by_status.to_dict(orient="index"),
    "shore_distance_km_underway": shore_underway.to_dict(),
}
json.dump(out, open("attack_calibration.json", "w"), indent=2, ensure_ascii=False)
print(json.dumps(out, indent=2, ensure_ascii=False))
