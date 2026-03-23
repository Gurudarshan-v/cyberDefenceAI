import streamlit as st
import pandas as pd
import time

from core import brain, predictor
from sim import stream as sim
from ui import styles

# ---------------- CONFIG ----------------
st.set_page_config(layout="wide")
styles.load_styles()

st.title("🛡️ Autonomous Cyber Defense System")

# ---------------- SESSION ----------------
if "logs" not in st.session_state:
    st.session_state.logs = []

if "data" not in st.session_state:
    st.session_state.data = pd.DataFrame(columns=["ip", "size", "status", "type"])

if "running" not in st.session_state:
    st.session_state.running = False

# ---------------- CONTROLS ----------------
c1, c2, c3 = st.columns(3)

if c1.button("▶ Start"):
    st.session_state.running = True

if c2.button("⏹ Stop"):
    st.session_state.running = False

if c3.button("🧹 Reset"):
    st.session_state.logs = []
    st.session_state.data = pd.DataFrame(columns=["ip", "size", "status", "type"])

mode = st.selectbox(
    "Simulation Mode",
    ["auto", "normal", "ddos", "bruteforce", "portscan", "exfiltration", "beaconing"]
)

# ---------------- UI AREAS ----------------
log_area = st.empty()
graph_area = st.empty()
status_area = st.empty()
info_area = st.empty()

# ---------------- RUN ----------------
if st.session_state.running:

    for _ in range(10):

        # -------- DATA --------
        data = sim.stream(mode)
        df = pd.DataFrame(data)

        st.session_state.data = pd.concat(
            [st.session_state.data, df],
            ignore_index=True
        ).tail(500)

        # -------- AI --------
        result = brain.evaluate(df)
        prediction = predictor.predict(df)
        attack_type = brain.classify(df)

        # -------- LOG --------
        log_msg = f"{attack_type} | {result} | {prediction}"
        st.session_state.logs.append(log_msg)

        # -------- LOG UI --------
        with log_area.container():
            st.subheader("📡 Live Logs")
            for l in st.session_state.logs[-10:]:
                st.text(l)

        # -------- GRAPH --------
        with graph_area.container():
            st.subheader("📊 Attack Distribution")

            fail_df = st.session_state.data[
                st.session_state.data['status'] == 'fail'
            ]

            if not fail_df.empty:
                type_counts = fail_df['type'].value_counts()
                st.bar_chart(type_counts)
            else:
                st.info("No attacks yet")

        # -------- STATUS --------
        with status_area.container():
            if "THREAT" in result:
                st.error(f"🚨 {result}")
            elif result == "LEARNING":
                st.warning("🧠 AI Learning...")
            else:
                st.success("✅ System Secure")

        # -------- INFO --------
        with info_area.container():
            st.subheader("🧠 AI Insights")
            st.write(f"Detected Attack: **{attack_type}**")
            st.write(f"Future Risk: **{prediction}**")

        time.sleep(0.5)

    # ✅ FIXED RERUN (WORKS IN ALL VERSIONS)
    if hasattr(st, "rerun"):
        st.rerun()
    else:
        st.experimental_rerun()