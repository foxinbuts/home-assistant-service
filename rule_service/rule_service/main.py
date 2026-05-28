from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Automation Rule Service")

class AutomationRequest(BaseModel):
    temp_inside: float
    temp_outside: float
    humidity_inside: float
    is_night: bool
    is_raining: bool
    security_active: bool
    motion_detected: bool

class AutomationResponse(BaseModel):
    ac_status: str       # "ON", "OFF"
    heating_status: str  # "ON", "OFF"
    security_status: str # "SAFE", "ALARM_TRIGGERED"
    recommendations: list[str]

@app.get("/health")
def health():
    return {"status": "healthy"}

@app.post("/rules/evaluate", response_model=AutomationResponse)
def evaluate_rules(req: AutomationRequest):
    ac_status = "OFF"
    heating_status = "OFF"
    security_status = "SAFE"
    recommendations = []

    # 1. Логика управления климатом
    if req.temp_inside > 25.0:
        if req.temp_outside < req.temp_inside:
            recommendations.append("На улице прохладнее, чем дома. Откройте окно для проветривания.")
        else:
            ac_status = "ON"
            recommendations.append("Кондиционер включен (температура внутри > 25°C).")
    elif req.temp_inside < 18.0:
        heating_status = "ON"
        recommendations.append("Отопление включено (температура внутри < 18°C).")
    else:
        recommendations.append("Климат в доме в пределах нормы.")

    # 2. Логика безопасности
    if req.security_active:
        if req.motion_detected:
            security_status = "ALARM_TRIGGERED"
            recommendations.append("КРИТИЧЕСКАЯ УГРОЗА: Обнаружено движение в режиме охраны! Сирена включена.")
        else:
            recommendations.append("Режим охраны активен, движение не обнаружено.")
    else:
        recommendations.append("Система охраны отключена.")

    return AutomationResponse(
        ac_status=ac_status,
        heating_status=heating_status,
        security_status=security_status,
        recommendations=recommendations
    )
