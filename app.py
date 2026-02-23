# import streamlit as st
# import pandas as pd
#
# from simulation import get_sensor_data
# from prediction import predict_failure
# from brain import decide_action
# from actions import create_ticket, send_alert
#
#
# # =====================================================
# # PAGE
# # =====================================================
# st.set_page_config(page_title="Maintenance Agent", layout="wide")
# st.title("🏭 Predictive Maintenance Control Center")
#
#
# # =====================================================
# # SESSION MEMORY
# # =====================================================
# if "chat" not in st.session_state:
#     st.session_state.chat = []
#
# if "history" not in st.session_state:
#     st.session_state.history = []
#
# if "data" not in st.session_state:
#     st.session_state.data = None
#
# if "prob" not in st.session_state:
#     st.session_state.prob = None
#
# if "level" not in st.session_state:
#     st.session_state.level = None
#
#
# # =====================================================
# # MACHINE SELECT
# # =====================================================
# machine_id = st.selectbox("Select Machine", ["M1", "M2", "M3"])
#
#
# # =====================================================
# # RUN MONITORING
# # =====================================================
# if st.button("▶ Run Monitoring"):
#
#     data = get_sensor_data(machine_id)
#     prob, level = predict_failure(data)
#
#     st.session_state.data = data
#     st.session_state.prob = prob
#     st.session_state.level = level
#
#     st.session_state.history.append({
#         "machine": machine_id,
#         "temperature": data["temperature"],
#         "vibration": data["vibration"],
#         "pressure": data["pressure"],
#         "running_hours": data["running_hours"],
#         "probability": prob,
#         "level": level,
#     })
#
#
# # =====================================================
# # DISPLAY CURRENT RUN
# # =====================================================
# if st.session_state.data:
#
#     data = st.session_state.data
#     prob = st.session_state.prob
#     level = st.session_state.level
#
#     col1, col2 = st.columns(2)
#
#     with col1:
#         st.subheader("📡 Sensor Data")
#         st.write(data)
#
#     with col2:
#         st.subheader("📉 Prediction")
#         st.write("Probability:", round(prob, 2))
#         st.write("Risk Level:", level)
#
#         # Health Score
#         st.subheader("❤️ Health Score")
#         health_score = int((1 - prob) * 100)
#
#         if health_score > 70:
#             st.success(f"{health_score}/100 – Healthy")
#         elif health_score > 40:
#             st.warning(f"{health_score}/100 – Monitor")
#         else:
#             st.error(f"{health_score}/100 – Critical")
#
#
# # =====================================================
# # AUTOMATIC DECISION
# # =====================================================
# if st.session_state.data:
#
#     st.subheader("🤖 Automatic AI Decision")
#     auto_decision = decide_action(
#         st.session_state.data,
#         st.session_state.prob,
#         st.session_state.level,
#     )
#
#     st.write(auto_decision)
#
#     if auto_decision.get("action") == "CREATE_TICKET":
#         st.success(create_ticket(auto_decision["reason"]))
#
#     elif auto_decision.get("action") == "SEND_ALERT":
#         st.error(send_alert(auto_decision["reason"]))
#
#     else:
#         st.info("✅ No action required.")
#
#
# # =====================================================
# # TRENDS
# # =====================================================
# if len(st.session_state.history) > 1:
#     st.subheader("📈 Sensor Trends")
#
#     df = pd.DataFrame(st.session_state.history)
#
#     st.line_chart(df[["temperature"]])
#     st.line_chart(df[["vibration"]])
#     st.line_chart(df[["pressure"]])
#
#
# # =====================================================
# # INCIDENT TIMELINE
# # =====================================================
# if len(st.session_state.history) > 0:
#     st.subheader("🕒 Incident Timeline")
#
#     for i, record in enumerate(st.session_state.history[::-1]):
#         st.write(
#             f"Run {len(st.session_state.history)-i}: "
#             f"Machine {record['machine']} | "
#             f"Risk {record['level']} | "
#             f"Prob {round(record['probability'],2)}"
#         )
#
#
# # =====================================================
# # FLEET OVERVIEW
# # =====================================================
# if len(st.session_state.history) > 0:
#     st.subheader("🏆 Fleet Overview")
#
#     df = pd.DataFrame(st.session_state.history)
#     latest = df.groupby("machine").tail(1)
#
#     st.dataframe(latest[["machine", "probability", "level"]])
#
#
# # =====================================================
# # CHAT WITH AGENT
# # =====================================================
# st.subheader("💬 Talk to Agent")
#
# st.info("""
# Try asking:
# - why is risk high?
# - eta?
# - cost?
# - which part?
# - is this safe?
# - force ticket
# - send alert
# """)
#
# user_input = st.text_input("Your message")
#
# if st.button("Send") and st.session_state.data:
#     decision = decide_action(
#         st.session_state.data,
#         st.session_state.prob,
#         st.session_state.level,
#         user_input,
#     )
#
#     st.session_state.chat.append(("You", user_input))
#
#     if "response" in decision:
#         st.session_state.chat.append(("Agent", decision["response"]))
#     else:
#         st.session_state.chat.append(("Agent", str(decision)))
#
#
# # Chat display
# st.subheader("🗨 Conversation")
#
# for sender, msg in st.session_state.chat:
#     if sender == "You":
#         st.markdown(f"🧑 **You:** {msg}")
#     else:
#         st.markdown(f"🤖 **Agent:** {msg}")
#
#
# # =====================================================
# # RESET
# # =====================================================
# if st.button("🔄 Reset System"):
#     st.session_state.chat = []
#     st.session_state.history = []
#     st.session_state.data = None
#     st.success("System reset.")


import gradio as gr
import pandas as pd

from simulation import get_sensor_data
from prediction import predict_failure
from brain import decide_action
from actions import create_ticket, send_alert


history = []
chat_history = []
current_state = {"data": None, "prob": None, "level": None}


# ==============================
# RUN MONITORING
# ==============================
def run_monitoring(machine_id):

    data = get_sensor_data(machine_id)
    prob, level = predict_failure(data)

    current_state["data"] = data
    current_state["prob"] = prob
    current_state["level"] = level

    history.append({
        "machine": machine_id,
        "temperature": data["temperature"],
        "vibration": data["vibration"],
        "pressure": data["pressure"],
        "running_hours": data["running_hours"],
        "probability": prob,
        "level": level,
    })

    health_score = int((1 - prob) * 100)

    result = f"""
### 📡 Sensor Data
{data}

### 📉 Prediction
Probability: {round(prob, 2)}  
Risk Level: {level}

### ❤️ Health Score
{health_score}/100
"""

    auto_decision = decide_action(data, prob, level)

    if auto_decision.get("action") == "CREATE_TICKET":
        action_msg = create_ticket(auto_decision["reason"])
    elif auto_decision.get("action") == "SEND_ALERT":
        action_msg = send_alert(auto_decision["reason"])
    else:
        action_msg = "✅ No action required."

    return result, action_msg


# ==============================
# CHAT FUNCTION
# ==============================
def chat_with_agent(message):

    if current_state["data"] is None:
        return "Run monitoring first."

    decision = decide_action(
        current_state["data"],
        current_state["prob"],
        current_state["level"],
        message,
    )

    if "response" in decision:
        return decision["response"]

    if decision.get("action") == "CREATE_TICKET":
        return create_ticket(decision["reason"])

    if decision.get("action") == "SEND_ALERT":
        return send_alert(decision["reason"])

    return str(decision)


# ==============================
# GRADIO UI
# ==============================
with gr.Blocks() as demo:

    gr.Markdown("# 🏭 Predictive Maintenance AI Agent")
    gr.Markdown("AI-powered industrial monitoring and decision system")

    machine_dropdown = gr.Dropdown(
        choices=["M1", "M2", "M3"],
        label="Select Machine",
        value="M1"
    )

    run_button = gr.Button("▶ Run Monitoring")

    output_box = gr.Markdown()
    action_box = gr.Markdown()

    run_button.click(
        run_monitoring,
        inputs=machine_dropdown,
        outputs=[output_box, action_box]
    )

    gr.Markdown("---")
    gr.Markdown("## 💬 Talk to Agent")

    chat_input = gr.Textbox(label="Ask something")
    chat_output = gr.Markdown()

    chat_input.submit(
        chat_with_agent,
        inputs=chat_input,
        outputs=chat_output
    )


demo.launch()