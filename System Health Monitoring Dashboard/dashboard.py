import streamlit as st
import psutil
import random
import time
import matplotlib.pyplot as plt

# -------------------------
# Page Config
# -------------------------
st.set_page_config(
    page_title="System Health Monitoring Dashboard",
    page_icon="🖥️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# -------------------------
# Sidebar Controls
# -------------------------
st.sidebar.header("⚙️ Controls")
monitoring = st.sidebar.checkbox("▶️ Start Monitoring", value=True)
refresh_rate = st.sidebar.slider("⏱ Refresh rate (seconds)", 1, 10, 2)

# -------------------------
# Dashboard Header
# -------------------------
st.title("🖥️ System Health Monitoring Dashboard")
st.markdown(
    "<hr style='border:1px solid #6c757d; margin-top:-10px; margin-bottom:20px;'>",
    unsafe_allow_html=True
)

# -------------------------
# Initialize Session State
# -------------------------
if "cpu_data" not in st.session_state:
    st.session_state.cpu_data = []
if "mem_data" not in st.session_state:
    st.session_state.mem_data = []
if "latency_data" not in st.session_state:
    st.session_state.latency_data = []
if "error_data" not in st.session_state:
    st.session_state.error_data = []
if "logs" not in st.session_state:
    st.session_state.logs = []

# -------------------------
# Monitoring Logic
# -------------------------
if monitoring:
    cpu = psutil.cpu_percent()
    mem = psutil.virtual_memory().percent
    latency = random.uniform(50, 250)  # fake latency
    errors = random.choice([0, 0, 0, 1])  # 25% chance of error

    st.session_state.cpu_data.append(cpu)
    st.session_state.mem_data.append(mem)
    st.session_state.latency_data.append(latency)
    st.session_state.error_data.append(errors)

    # Keep only last 30 samples
    if len(st.session_state.cpu_data) > 30:
        st.session_state.cpu_data.pop(0)
        st.session_state.mem_data.pop(0)
        st.session_state.latency_data.pop(0)
        st.session_state.error_data.pop(0)

    # Alerts
    if mem > 85:
        st.session_state.logs.append(f"⚠️ High Memory Usage: {mem:.1f}%")
    if latency > 150:
        st.session_state.logs.append(f"📡 High Latency Detected: {latency:.2f} ms")
    if errors > 0:
        st.session_state.logs.append("❌ Error log detected")

    # Keep last 10 logs
    st.session_state.logs = st.session_state.logs[-10:]

# -------------------------
# Metrics Row
# -------------------------
col1, col2, col3, col4 = st.columns(4)
col1.metric("💻 CPU Usage (%)", f"{st.session_state.cpu_data[-1] if st.session_state.cpu_data else 0:.1f}")
col2.metric("🧠 Memory Usage (%)", f"{st.session_state.mem_data[-1] if st.session_state.mem_data else 0:.1f}")
col3.metric("📶 Latency (ms)", f"{st.session_state.latency_data[-1] if st.session_state.latency_data else 0:.2f}")
col4.metric("❗ Errors", f"{sum(st.session_state.error_data)}")

st.markdown("---")

# -------------------------
# Charts + Logs side by side
# -------------------------
col5, col6 = st.columns([2, 1])  # chart wider, logs narrower

with col5:
    st.subheader("📊 Performance Trends (last 30 samples)")
    fig, ax = plt.subplots(figsize=(8, 2.5))  # ✅ Smaller graph size
    ax.plot(st.session_state.cpu_data, label="CPU %", marker="o", color="#1f77b4")
    ax.plot(st.session_state.mem_data, label="Memory %", marker="o", color="#ff7f0e")
    ax.plot(st.session_state.latency_data, label="Latency (ms)", marker="o", color="#2ca02c")

    ax.set_ylim(
        0,
        100 if max(st.session_state.mem_data + [0]) <= 100 else max(st.session_state.mem_data + [0]) + 50
    )
    ax.set_xlabel("Time (samples)")
    ax.set_ylabel("Value")
    ax.set_title("System Metrics Trend")
    ax.legend()

    st.pyplot(fig)

with col6:
    st.subheader("📜 System Logs")
    st.info("\n".join(st.session_state.logs) if st.session_state.logs else "✅ System running smoothly")

# -------------------------
# Pause message
# -------------------------
if not monitoring:
    st.warning("⏸ Monitoring is stopped. Enable 'Start Monitoring' from sidebar to continue.")
else:
    time.sleep(refresh_rate)
    st.rerun()
