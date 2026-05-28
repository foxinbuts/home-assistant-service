import os
import streamlit as st
import httpx

st.set_page_config(page_title="IoT Smart Home Simulator", layout="wide")

SENSOR_SERVICE_URL = os.getenv("SENSOR_SERVICE_URL")
RULE_SERVICE_URL = os.getenv("RULE_SERVICE_URL")

# Проверка конфигурации (By-design)
if not SENSOR_SERVICE_URL or not RULE_SERVICE_URL:
    st.error("Ошибка конфигурации: Переменные окружения SENSOR_SERVICE_URL или RULE_SERVICE_URL не заданы!")
    st.stop()

st.title("🏡 Панель управления Умным Домом (IoT Dashboard)")
st.write("Имитируйте показания датчиков и отслеживайте реакцию автоматики в реальном времени.")

col1, col2 = st.columns(2)

with col1:
    st.header("🎛 Внутренние датчики и безопасность")
    
    st.subheader("Показания в комнате")
    temp_inside = st.slider("Температура внутри (°C)", min_value=10.0, max_value=40.0, value=22.0, step=0.5)
    humidity_inside = st.slider("Влажность внутри (%)", min_value=10, max_value=100, value=50, step=1)
    
    st.subheader("Охрана")
    security_active = st.checkbox("Активировать режим охраны", value=False)
    motion_detected = st.checkbox("Зафиксировано движение", value=False)

with col2:
    st.header("🌦 Датчики внешней среды (Sensor Service)")
    time_of_day = st.selectbox("Время суток снаружи", ["Day", "Night"])

    # Запрос данных внешней среды у Sensor Service
    try:
        response = httpx.get(f"{SENSOR_SERVICE_URL}/sensors/outdoor/{time_of_day}")
        response.raise_for_status()
        outdoor_data = response.json()
        
        temp_outside = outdoor_data["temp_outside"]
        humidity_outside = outdoor_data["humidity_outside"]
        is_raining = outdoor_data["is_raining"]
        is_night = outdoor_data["is_night"]

        st.write(f"**Температура на улице:** {temp_outside} °C")
        st.write(f"**Влажность на улице:** {humidity_outside} %")
        st.write(f"**Погода:** {'Идет дождь' if is_raining else 'Ясно'}")
    except Exception as e:
        st.error(f"Не удалось получить данные от Sensor Service: {e}")
        st.stop()

st.markdown("---")
st.header("🤖 Результаты автоматизации (Automation Rule Engine)")

# Формирование запроса для Rule Service
rule_payload = {
    "temp_inside": temp_inside,
    "temp_outside": temp_outside,
    "humidity_inside": float(humidity_inside),
    "is_night": is_night,
    "is_raining": is_raining,
    "security_active": security_active,
    "motion_detected": motion_detected
}

if st.button("Запустить расчет правил автоматики"):
    try:
        rule_response = httpx.post(f"{RULE_SERVICE_URL}/rules/evaluate", json=rule_payload)
        rule_response.raise_for_status()
        result = rule_response.json()

        col_res1, col_res2, col_res3 = st.columns(3)

        with col_res1:
            st.metric("Кондиционер (AC)", result["ac_status"])
        with col_res2:
            st.metric("Отопление (Heating)", result["heating_status"])
        with col_res3:
            security_state = result["security_status"]
            if security_state == "ALARM_TRIGGERED":
                st.error("🚨 СИРЕНА ВКЛЮЧЕНА (ОБНАРУЖЕНО ДВИЖЕНИЕ!)")
            else:
                st.success("🔒 Система в безопасности")

        st.subheader("📋 Рекомендации систем:")
        for rec in result["recommendations"]:
            st.write(f"- {rec}")

    except Exception as e:
        st.error(f"Не удалось получить ответ от Rule Service: {e}")
