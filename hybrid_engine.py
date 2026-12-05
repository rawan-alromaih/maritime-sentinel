import json
import numpy as np

def compute_hybrid_risk(ais_risk_score: float, yolo_confidence: float, distance_km: float) -> dict:
    """
    دمج خطر مسار AIS مع كشف YOLO البصري بناءً على المسافة الفاصلة
    """
    # تحديد أوزان الدمج التكيفية حسب المسافة
    if distance_km > 3.0:
        w_ais, w_yolo = 0.85, 0.15  # الاعتماد الأكبر على المسار للمسافات البعيدة
    elif distance_km > 1.0:
        w_ais, w_yolo = 0.60, 0.40  # دمج متوازن للمسافات المتوسطة
    else:
        w_ais, w_yolo = 0.35, 0.65  # الاعتماد الأكبر على الرؤية البصرية للتقاطع القريب

    # حساب درجة الخطر المدمجة (من 0 إلى 100%)
    hybrid_score = (w_ais * ais_risk_score) + (w_yolo * (yolo_confidence * 100))
    
    # تحديد مستوى التهديد النهائي
    if hybrid_score >= 70.0:
        threat_level = "HIGH"
    elif hybrid_score >= 40.0:
        threat_level = "MEDIUM"
    else:
        threat_level = "LOW"
        
    return {
        "hybrid_score": round(hybrid_score, 2),
        "threat_level": threat_level,
        "weights_used": {"w_ais": w_ais, "w_yolo": w_yolo}
    }

# تجربة سريعة للنظام الهجين
if __name__ == "__main__":
    # تجربة 1: قارب بعيد على مسافة 4.5 كم (كشف AIS عالي، YOLO ضعيف)
    test1 = compute_hybrid_risk(ais_risk_score=95.0, yolo_confidence=0.38, distance_km=4.5)
    print("Test 1 (Far Target):", test1)

    # تجربة 2: قارب قريب على مسافة 0.8 كم (كشف AIS متوسط، YOLO مرتفع)
    test2 = compute_hybrid_risk(ais_risk_score=50.0, yolo_confidence=0.88, distance_km=0.8)
    print("Test 2 (Close Target):", test2)