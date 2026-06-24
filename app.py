import streamlit as st
import subprocess
import os

# --- PREMIUM DASHBOARD WINDOW CONFIGURATION ---
st.set_page_config(
    page_title="Teyzix Core | Next-Gen Backup Hub",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- ADVANCED CYBERPUNK CSS DESIGN INJECTOR ---
st.markdown("""
    <style>
    /* Global App Overrides */
    .stApp { background-color: #0b0f19; color: #e2e8f0; }
    .block-container { padding-top: 1.5rem !important; }
    
    /* Premium Header Hero */
    .hero-container {
        background: linear-gradient(135deg, rgba(30, 41, 59, 0.5), rgba(15, 23, 42, 0.8));
        padding: 30px;
        border-radius: 16px;
        border: 1px solid rgba(56, 189, 248, 0.2);
        box-shadow: 0 4px 30px rgba(0, 0, 0, 0.4);
        margin-bottom: 25px;
        text-align: center;
    }
    .hero-title {
        font-size: 3rem;
        font-weight: 900;
        background: linear-gradient(to right, #00f2fe, #4facfe);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 5px;
        letter-spacing: -1px;
    }
    .hero-subtitle { font-size: 1.1rem; color: #94a3b8; font-weight: 400; }
    
    /* Interactive Glassmorphic Metric Cards */
    .neon-card {
        background: rgba(30, 41, 59, 0.4);
        border-radius: 12px;
        padding: 22px;
        text-align: center;
        border: 1px solid rgba(255, 255, 255, 0.05);
        box-shadow: 0 8px 16px rgba(0,0,0,0.2);
        transition: transform 0.3s ease, border 0.3s ease;
    }
    .neon-card:hover {
        transform: translateY(-5px);
        border: 1px solid rgba(56, 189, 248, 0.5);
    }
    .neon-value { font-size: 2.2rem; font-weight: 800; margin-top: 5px; }
    
    /* Status-Specific Neon Glows */
    .glow-cyan { color: #00f2fe; text-shadow: 0 0 12px rgba(0,242,254,0.4); }
    .glow-green { color: #10b981; text-shadow: 0 0 12px rgba(16,185,129,0.4); }
    .glow-purple { color: #a855f7; text-shadow: 0 0 12px rgba(168,85,247,0.4); }
    
    /* Beautiful Custom Borders for Workspace Divisions */
    .section-title {
        font-size: 1.4rem;
        font-weight: 700;
        color: #f8fafc;
        border-left: 4px solid #00f2fe;
        padding-left: 12px;
        margin-bottom: 15px;
        margin-top: 10px;
    }
    
    /* Style tab bar neatly */
    .stTabs [data-baseweb="tab-list"] { gap: 10px; }
    .stTabs [data-baseweb="tab"] {
        background-color: rgba(30, 41, 59, 0.4) !important;
        border: 1px solid rgba(255,255,255,0.05) !important;
        border-radius: 8px !important;
        padding: 10px 20px !important;
        color: #94a3b8 !important;
    }
    .stTabs [data-baseweb="tab"][aria-selected="true"] {
        background: linear-gradient(135deg, #4facfe, #00f2fe) !important;
        color: #0b0f19 !important;
        font-weight: 700 !important;
    }
    </style>
""", unsafe_allow_html=True)

# --- HEADER HERO BANNER ---
st.markdown("""
    <div class="hero-container">
        <div class="hero-title">⚡ TEYZIX CORE AUTOMATION MATRIX</div>
        <div class="hero-subtitle">Task ID: PY-2 &bull; Quantum-Grade Hot Redundancy & Recovery System</div>
    </div>
""", unsafe_allow_html=True)

# --- BACKEND PRE-FETCH (Powering the Interactive UI Counters) ---
status_res = subprocess.run(["python", "-m", "src.teyzix_backup.cli", "status"], capture_output=True, text=True)
history_res = subprocess.run(["python", "-m", "src.teyzix_backup.cli", "history"], capture_output=True, text=True)
backup_count = len(history_res.stdout.strip().split('\n')) if history_res.returncode == 0 and history_res.stdout.strip() else 0
last_pulse = "SUCCESS" if "SUCCESS" in status_res.stdout else "STANDBY"

# --- HOVER-ANIMATED LIVE COUNTERS ---
c1, c2, c3 = st.columns(3)
with c1:
    st.markdown(f"""
        <div class="neon-card">
            <div style="color: #94a3b8; font-size: 0.9rem; font-weight:600; letter-spacing:1px;">ENGINE MATRIX STATE</div>
            <div class="neon-value glow-cyan">ONLINE</div>
        </div>
    """, unsafe_allow_html=True)
with c2:
    st.markdown(f"""
        <div class="neon-card">
            <div style="color: #94a3b8; font-size: 0.9rem; font-weight:600; letter-spacing:1px;">PROTECTED ARCHIVES</div>
            <div class="neon-value glow-purple">{backup_count} Versions</div>
        </div>
    """, unsafe_allow_html=True)
with c3:
    color_class = "glow-green" if last_pulse == "SUCCESS" else "glow-cyan"
    st.markdown(f"""
        <div class="neon-card">
            <div style="color: #94a3b8; font-size: 0.9rem; font-weight:600; letter-spacing:1px;">LAST OPERATION PULSE</div>
            <div class="neon-value {color_class}">{last_pulse}</div>
        </div>
    """, unsafe_allow_html=True)

st.write("")
st.write("")

# --- SIDEBAR AUTOMATION NODE ---
with st.sidebar:
    st.markdown("<h2 style='color:#00f2fe; margin-top:0;'>⚙️ Core Overrides</h2>", unsafe_allow_html=True)
    st.write("Control engine automation intervals instantly.")
    
    st.markdown("### 📅 Cron Scheduling Engine")
    cron_input = st.text_input("Cron Interval Expression:", value="*/5 * * * *", help="Customize automatic run patterns.")
    
    if st.button("🔌 Deploy Background Worker", type="primary", use_container_width=True):
        with st.status("Injecting background micro-scheduler daemon...", expanded=True) as status_node:
            res = subprocess.run(
                ["python", "-m", "src.teyzix_backup.cli", "schedule", "--source", ".\\src", "--cron", cron_input],
                capture_output=True, text=True
            )
            if res.returncode == 0:
                status_node.update(label="🚀 Daemon Deployed Successfully!", state="complete", expanded=False)
                st.toast("Automation Cron Sequence Engaged!", icon="🔮")
            else:
                status_node.update(label="💥 Deployment Fault Encountered", state="error", expanded=True)
                st.code(res.stderr)
                
    st.divider()
    st.markdown("### 🎛️ Diagnostic Queries")
    if st.button("📡 Extract Configuration Variables", use_container_width=True):
        conf_data = subprocess.run(["python", "-m", "src.teyzix_backup.cli", "config"], capture_output=True, text=True)
        st.code(conf_data.stdout, language="ini")

# --- CENTRAL WORKSPACE INTERFACES ---
ui_tabs = st.tabs(["🚀 Command Matrix", "📊 Live Telemetry Logs", "🔐 Cryptographic Audits"])

with ui_tabs[0]:
    left_col, right_col = st.columns(2, gap="large")
    
    with left_col:
        st.markdown("<div class='section-title'>📤 Hot Archive Engine</div>", unsafe_allow_html=True)
        src_path = st.text_input("Target File/Directory System Path:", value=".\\src")
        
        if st.button("⚡ Fire Instant Backup Snapshot", type="primary", use_container_width=True):
            with st.spinner("Locking file handlers, building snapshot manifests..."):
                res = subprocess.run(
                    ["python", "-m", "src.teyzix_backup.cli", "backup", "--source", src_path],
                    capture_output=True, text=True
                )
                if res.returncode == 0:
                    st.toast("Snapshot locked into secure sector!", icon="🔐")
                    st.success("🎉 Backup Pipeline Executed Safely!")
                    st.code(res.stdout, language="bash")
                else:
                    st.error("Engine pipeline execution disrupted.")
                    st.code(res.stderr)
                    
    with right_col:
        st.markdown("<div class='section-title'>⏪ Disaster Rollback Core</div>", unsafe_allow_html=True)
        tgt_id = st.text_input("Target Safe-State ID String:", placeholder="e.g., 20260620085518")
        restore_path = st.text_input("Restoration Target Sector Node Path:", value=".\\restored_src")
        
        if st.button("💎 Execute System State Reversal", use_container_width=True):
            if not tgt_id:
                st.error("Aborted: System state reversal requires a valid snapshot ID hash.")
            else:
                with st.spinner("Unpacking file trees, synchronizing storage sectors..."):
                    res = subprocess.run(
                        ["python", "-m", "src.teyzix_backup.cli", "restore", "--backup-id", tgt_id, "--target", restore_path],
                        capture_output=True, text=True
                    )
                    if res.returncode == 0:
                        st.balloons()
                        st.success("💎 Recovery Matrix Reversal Successful!")
                        st.code(res.stdout, language="bash")
                    else:
                        st.error("Rollback process failed.")
                        st.code(res.stderr)

with ui_tabs[1]:
    st.markdown("<div class='section-title'>📊 Storage History Database & State Logs</div>", unsafe_allow_html=True)
    
    if history_res.returncode == 0 and history_res.stdout.strip():
        st.code(history_res.stdout, language="properties")
    else:
        st.warning("No active snapshot version sets detected within the system history table.")
        
    with st.expander("📝 Inspect Latest Telemetry Diagnostic Trace", expanded=True):
        if status_res.returncode == 0:
            st.code(status_res.stdout, language="yaml")

with ui_tabs[2]:
    st.markdown("<div class='section-title'>🔐 Cryptographic Integrity Auditing</div>", unsafe_allow_html=True)
    st.write("Compare point-in-time snapshot file trees against active hashes to detect system file injection or bit-rot.")
    
    audit_id = st.text_input("Input Snapshot Identification ID String:", placeholder="e.g., 20260620085518", key="audit_id_field")
    
    if st.button("🛡️ Compute Real-Time Hash Matrix Verification", use_container_width=True):
        if not audit_id:
            st.error("Audit aborted: An explicit target ID is required.")
        else:
            with st.spinner("Executing recursive byte array checksum verification..."):
                res = subprocess.run(
                    ["python", "-m", "src.teyzix_backup.cli", "verify", "--backup-id", audit_id],
                    capture_output=True, text=True
                )
                if "is valid" in res.stdout or res.returncode == 0:
                    st.success(f"🔒 Security Validation Cleared: SHA-256 signatures are authenticated. {res.stdout}")
                else:
                    st.error(f"⚠️ Integrity Verification Discrepancy Found: {res.stderr if res.stderr else res.stdout}")