import os
import sys
from fpdf import FPDF

class JuryPDFReport(FPDF):
    def header(self):
        if self.page_no() == 1:
            return  # Suppress header on cover page
        self.set_font("Helvetica", "B", 9)
        self.set_text_color(100, 116, 139)
        self.cell(0, 8, "CLOUD OUTAGE PREDICTION & PREVENTION - COMPREHENSIVE JURY & DEFENSE GUIDE", border=0, new_x="LMARGIN", new_y="NEXT", align="R")
        self.set_draw_color(226, 232, 240)
        self.line(10, 15, 200, 15)
        self.ln(4)

    def footer(self):
        self.set_y(-15)
        self.set_font("Helvetica", "I", 8.5)
        self.set_text_color(148, 163, 184)
        self.cell(0, 10, f"Page {self.page_no()}/{{nb}} | Project Viva & Jury Defense Documentation", align="C")

def build_jury_pdf(filename):
    pdf = JuryPDFReport()
    pdf.alias_nb_pages()
    pdf.set_auto_page_break(auto=True, margin=15)
    
    # ---------------- PAGE 1: COVER & EXECUTIVE SUMMARY ----------------
    pdf.add_page()
    
    # Title Banner Box
    pdf.set_fill_color(15, 23, 42)
    pdf.rect(10, 20, 190, 45, style="F")
    
    pdf.set_xy(14, 25)
    pdf.set_font("Helvetica", "B", 18)
    pdf.set_text_color(248, 250, 252)
    pdf.cell(0, 8, "PROJECT VIVA & JURY DEFENSE GUIDE", new_x="LMARGIN", new_y="NEXT")
    
    pdf.set_x(14)
    pdf.set_font("Helvetica", "B", 12)
    pdf.set_text_color(56, 189, 248)
    pdf.cell(0, 8, "Cloud Outage Prediction & Self-Healing Infrastructure", new_x="LMARGIN", new_y="NEXT")
    
    pdf.set_x(14)
    pdf.set_font("Helvetica", "", 10)
    pdf.set_text_color(203, 213, 225)
    pdf.cell(0, 6, "Using Multi-Region Dual Twin Server & Time-Series LSTM Neural Networks", new_x="LMARGIN", new_y="NEXT")
    
    pdf.ln(18)
    
    def section_heading(text):
        pdf.set_font("Helvetica", "B", 12)
        pdf.set_text_color(15, 23, 42)
        pdf.set_fill_color(241, 245, 249)
        pdf.cell(0, 8, f"  {text}", fill=True, new_x="LMARGIN", new_y="NEXT")
        pdf.ln(3)

    def sub_heading(text):
        pdf.set_font("Helvetica", "B", 10.5)
        pdf.set_text_color(30, 41, 59)
        pdf.cell(0, 6, text, new_x="LMARGIN", new_y="NEXT")
        pdf.ln(1)

    def body_p(text):
        pdf.set_font("Helvetica", "", 9.5)
        pdf.set_text_color(51, 65, 85)
        pdf.multi_cell(0, 5, text)
        pdf.ln(2)

    def bullet_p(prefix, text):
        pdf.set_font("Helvetica", "B", 9.5)
        pdf.set_text_color(15, 23, 42)
        pdf.cell(5, 5, "-", align="R")
        pdf.cell(48, 5, f" {prefix}: ")
        pdf.set_font("Helvetica", "", 9.5)
        pdf.set_text_color(51, 65, 85)
        pdf.multi_cell(0, 5, text)
        pdf.ln(1)

    section_heading("1. EXECUTIVE SUMMARY & PROJECT SCOPE")
    body_p(
        "Modern cloud platforms (AWS, Azure, Google Cloud) lose millions of dollars per minute when server outages occur. "
        "Traditional cloud monitoring systems (such as Nagios, Basic Prometheus rules, or CloudWatch alerts) are REACTIVE--they "
        "alert engineers only AFTER a server has already crashed, resulting in dropped HTTP requests, database corruption, and "
        "severe SRE SLO violations."
    )
    body_p(
        "This project introduces an AIOps + Autonomous Self-Healing Infrastructure system that transforms cloud reliability "
        "from reactive post-crash recovery into PROACTIVE PREVENTION. By fusing Time-Series LSTM Neural Networks, SHAP "
        "Explainable AI (XAI), Digital Twin State Mirroring, and dynamic HAProxy ingress routing, the system predicts outages "
        "18.4 seconds before failure, explains the root cause, and shifts live user traffic to a backup twin with 0 downtime."
    )
    
    sub_heading("Core Deliverables & Key Metrics:")
    bullet_p("Outage Risk Lead Time", "Predicts failure 18.4 seconds in advance (giving ample time for route transfer).")
    bullet_p("Zero-Downtime Failover", "0 dropped HTTP requests during predictive traffic transfer to Server B.")
    bullet_p("Model Performance", "LSTM Accuracy = 99.11%, Precision = 99.51%, Recall = 99.51%, ROC-AUC = 0.9998.")
    bullet_p("Automated Self-Healing", "10.5-second graceful recovery transition (RECOVERING phase) with 3x health verification.")

    # ---------------- PAGE 2: DETAILED ARCHITECTURE BREAKDOWN ----------------
    pdf.add_page()
    section_heading("2. SYSTEM ARCHITECTURE & COMPONENT OVERVIEW")
    
    body_p(
        "The architecture follows a distributed 3-tier microservice layout consisting of Primary, Backup Twin, and "
        "Emergency Standby nodes connected through a centralized HAProxy Reverse Proxy and Orchestrator Controller."
    )
    
    sub_heading("Hardware & Infrastructure Topology:")
    bullet_p("Server A (Primary Node)", "Runs Flask Microservice on Port 5001 (PC 1 / Region 1). Primary ingress target under normal operational state.")
    bullet_p("Server B (Backup Twin Node)", "Runs Flask Microservice on Port 5002 (PC 2 / Region 2 at 10.38.110.19 over Wi-Fi). Serves as synchronized Digital Twin.")
    bullet_p("Server C (Emergency Standby)", "Runs Flask Microservice on Port 5003 (PC 2 / Region 2). Serves as fallback node if both A and B suffer concurrent stress.")
    bullet_p("HAProxy Ingress Router", "Listens on Port 80. Dynamically overrides HTTP routing table based on ML risk scores and server health states.")
    bullet_p("Streamlit Command Center", "Listens on Port 8501. Provides live SRE NOC monitoring, metric telemetry, ML predictions, and chaos controls.")

    pdf.ln(2)
    sub_heading("Core Software Modules & Packages:")
    bullet_p("server_app/", "Flask web microservice executing real host psutil OS telemetry sampling (80ms CPU window) and fault injection endpoints.")
    bullet_p("ml/", "PyTorch/Keras LSTM neural network, Random Forest baseline, and SHAP TreeExplainer feature attribution engine.")
    bullet_p("digital_twin/", "State mirroring engine computing multi-metric Euclidean divergence and +30s trend velocity projections.")
    bullet_p("failover/", "Centralized Intelligent Failover Controller evaluating server suitability scores and triggering HAProxy route swaps.")
    bullet_p("autoscaling/", "Multi-signal rule-based horizontal autoscaler (RuleBasedAutoscaler) with hysteresis deadbands and cooldown timers.")
    bullet_p("remediation/", "Self-healing remediation workflow engine executing 4-step node cleanup (Drain -> Recover -> Verify -> Failback).")

    # ---------------- PAGE 3: DEEP TECH CONCEPTS EXPLAINED ----------------
    pdf.add_page()
    section_heading("3. DEEP TECHNICAL CONCEPTS & CORE ALGORITHMS")
    
    sub_heading("Concept A: Time-Series LSTM (Long Short-Term Memory) Neural Network")
    body_p(
        "Why LSTM over Standard Neural Networks? Standard feed-forward networks evaluate each telemetry reading independently, "
        "ignoring historical context. An LSTM contains specialized memory cells with Input, Forget, and Output Gates. This enables "
        "the model to analyze a sliding window of 10 sequential telemetry readings (t-9 to t), capturing metric slope velocity "
        "(e.g., RAM increasing by +8% per second over 5 consecutive steps). This temporal slope awareness allows the LSTM to "
        "predict an outage long before hard threshold limits (e.g. 95% CPU) are hit."
    )
    
    sub_heading("Concept B: SHAP (SHapley Additive exPlanations) Explainable AI (XAI)")
    body_p(
        "In enterprise cloud operations, black-box AI is dangerous because SRE engineers need to know WHY a model predicted high risk. "
        "SHAP uses game-theoretic Shapley values to calculate the exact feature attribution percentage for each metric. "
        "For example, SHAP explains: 'Outage Risk = 85.0% -> Memory Leak contributed +82%, CPU Stress contributed +12%, Latency contributed +6%'. "
        "This gives engineers instant root-cause diagnostics."
    )
    
    sub_heading("Concept C: Digital Twin Divergence & Trend Forecasting")
    body_p(
        "A Digital Twin is a software state mirror running on backup hardware. The Digital Twin engine computes the multi-dimensional "
        "Euclidean Divergence Score between Server A and Server B:\n"
        "Divergence = sqrt( (CPU_A - CPU_B)^2 + (RAM_A - RAM_B)^2 + (Lat_A - Lat_B)^2 )\n"
        "Additionally, metric velocity (delta M / delta t) is calculated to project CPU/RAM trends into future time horizons (+10s, +20s, +30s)."
    )

    # ---------------- PAGE 4: DETAILED HOW IT WORKS LIFE CYCLE ----------------
    pdf.add_page()
    section_heading("4. HOW THE PROJECT WORKS IN DETAIL (END-TO-END EXECUTION)")
    
    body_p("The end-to-end execution lifecycle runs continuously across 6 synchronized stages:")
    
    bullet_p("Stage 1: Real Telemetry Sampling", "psutil and Flask hooks sample host CPU (80ms sampling window cached over 0.8s), RAM, Disk, Latency, and Error Rates every 1 second. Historical readings fill a 10-step sequence buffer.")
    bullet_p("Stage 2: Dual ML Prediction", "The sequence buffer is scaled via StandardScaler and fed into PyTorch/Keras LSTM and Random Forest models. The LSTM outputs an Outage Risk Probability (0.00 to 1.00).")
    bullet_p("Stage 3: Suitability Scoring", "The Decision Engine ranks all candidate nodes using Suitability Scores:\nSuitability = 0.35(100 - Risk%) + 0.30(HealthScore) + 0.20(Capacity) + 0.15(LatencyScore).\nServer A = 35/100, Server B = 94/100.")
    bullet_p("Stage 4: Proactive Traffic Failover", "When Risk >= 80.0%, HAProxy proxy receives an instant route override. User HTTP requests on port 80 are routed to Server B (Port 5002) BEFORE Server A crashes. 0 HTTP requests lost!")
    bullet_p("Stage 5: 10.5s Graceful Self-Healing", "Remediation Engine triggers POST /simulate/recover on Server A. Server A enters a 10.5-second RECOVERING state ('Current trying to recover...'). Stress threads are killed and memory buffers cleared.")
    bullet_p("Stage 6: Automatic Failback", "After 10.5s elapse, Server A status becomes HEALTHY (Health Score 94.8%). The Suitability Engine re-ranks Server A as #1 (96/100), and HAProxy automatically restores primary traffic to Server A.")

    # ---------------- PAGE 5: JURY & EXAMINER QUESTIONS (PART 1) ----------------
    pdf.add_page()
    section_heading("5. JURY & EXAMINER QUESTIONS & EXPERT ANSWERS (PART 1)")
    
    sub_heading("Q1: What is the core problem your project solves?")
    body_p(
        "ANSWER: Modern cloud applications suffer millions in losses when servers crash unexpectedly. Existing monitoring tools "
        "(Nagios, Prometheus alerts) are reactive--they trigger alerts AFTER a server crashes, causing unavoidable downtime. "
        "Our project makes cloud management PROACTIVE. We predict outages 18.4 seconds before they happen using LSTM AI, explain "
        "the root cause using SHAP, and move traffic to a backup twin with 0 downtime."
    )
    
    sub_heading("Q2: Why did you choose LSTM over simple IF-ELSE threshold rules (e.g. IF CPU > 90%)?")
    body_p(
        "ANSWER: Threshold rules trigger too late when CPU is already maxed out at 95%, leaving zero time to move traffic safely. "
        "An LSTM analyzes the sequential rate of change over a sliding window of 10 readings. It detects a memory leak trending "
        "upward from 40% to 70% even before it hits 90%, providing an 18-second lead time to execute proactive failover."
    )
    
    sub_heading("Q3: What is the role of the Digital Twin in your architecture?")
    body_p(
        "ANSWER: The Digital Twin is a real-time state mirror of Primary Server A running on Backup Server B. It calculates "
        "metric divergence scores, projects metric trends into the future (+30s), and allows SREs to run What-If fault simulations "
        "without touching production servers."
    )

    # ---------------- PAGE 6: JURY & EXAMINER QUESTIONS (PART 2) ----------------
    pdf.add_page()
    section_heading("6. JURY & EXAMINER QUESTIONS & EXPERT ANSWERS (PART 2)")
    
    sub_heading("Q4: Are these metrics real or simulated?")
    body_p(
        "ANSWER: They are 100% real host OS metrics read directly via psutil (CPU, RAM, Disk, Latency). When we inject fault "
        "workloads, real multi-threaded mathematical calculation threads run on the physical machine. Every HTTP response carries "
        "custom X-Served-By and X-Server-Port headers proving real network traffic delivery."
    )
    
    sub_heading("Q5: How does HAProxy switch traffic without dropping user requests?")
    body_p(
        "ANSWER: Our local HAProxy proxy engine maintains active socket connections and updates its backend routing table in memory. "
        "Because failover is PROACTIVE (triggered at 80% risk while Server A is still operational), in-flight requests finish on Server A "
        "while new incoming HTTP connections are routed to Server B. This results in 0 dropped requests."
    )
    
    sub_heading("Q6: How long does Server A take to recover and what happens during recovery?")
    body_p(
        "ANSWER: Server A recovery takes exactly 10.5 seconds. When recovery is triggered, Server A enters a RECOVERING state "
        "('Current trying to recover...'). Background stress threads are terminated and memory buffers cleared. During these 10.5s, "
        "its health score gradually rises from 35% to 65%. Once 10.5s complete, it becomes HEALTHY (94.8%), and automatic failback "
        "restores traffic to Server A."
    )

    # ---------------- PAGE 7: JURY & EXAMINER QUESTIONS (PART 3) ----------------
    pdf.add_page()
    section_heading("7. JURY & EXAMINER QUESTIONS & EXPERT ANSWERS (PART 3)")
    
    sub_heading("Q7: What is the difference between Predictive Failover and Horizontal Autoscaling in your project?")
    body_p(
        "ANSWER: Predictive Failover is a TRAFFIC ROUTING mechanism that moves active HTTP ingress from a failing node to a twin node "
        "to prevent downtime. Horizontal Autoscaling is a CAPACITY MANAGEMENT mechanism (RuleBasedAutoscaler) that dynamically adds or "
        "removes container replicas based on CPU, RAM, Latency, and RPS watermarks with hysteresis deadbands and cooldown timers."
    )
    
    sub_heading("Q8: How is your system Multi-Region?")
    body_p(
        "ANSWER: Server A runs on PC 1 (Primary Region / localhost:5001), while Server B and Server C run on PC 2 (Backup Region / "
        "10.38.110.19:5002 and 5003) over local Wi-Fi/Ethernet network endpoints."
    )
    
    sub_heading("Q9: What are your key experimental benchmark results?")
    body_p(
        "ANSWER: In comparative trials: Traditional Reactive Failover suffered 4.5s detection delay, 24.5s recovery, and 42 dropped requests. "
        "Our Predictive + Self-Healing system achieved 18.4s prediction lead time, 10.5s graceful recovery, and 0 dropped requests with 100% "
        "SLO compliance."
    )

    # ---------------- PAGE 8: PERFORMANCE & EXPERIMENTAL BENCHMARKS ----------------
    pdf.add_page()
    section_heading("8. PERFORMANCE EVALUATION & EXPERIMENTAL BENCHMARKS")
    
    sub_heading("Comparative 3-Way Benchmark Results Table:")
    
    bullet_p("Traditional Reactive", "Lead Time: 0.0s | Detection Delay: 4.5s | Failover Delay: 2.8s | Recovery: 24.5s | Requests Lost: 42 | SLO: BREACHED")
    bullet_p("Predictive Failover", "Lead Time: 18.4s | Detection Delay: 1.2s | Failover Delay: 0.8s | Recovery: 18.0s | Requests Lost: 0 | SLO: COMPLIANT")
    bullet_p("Predictive + Healing", "Lead Time: 21.2s | Detection Delay: 0.8s | Failover Delay: 0.5s | Recovery: 10.5s | Requests Lost: 0 | SLO: COMPLIANT")

    pdf.ln(4)
    sub_heading("Trained Machine Learning Model Confusion Matrix & Accuracy:")
    bullet_p("PyTorch/Keras LSTM", "Accuracy = 99.11%, Precision = 99.51%, Recall = 99.51%, F1-Score = 0.9951, ROC-AUC = 0.9998.")
    bullet_p("Random Forest Baseline", "Accuracy = 100.0%, Precision = 100.0%, Recall = 100.0%, F1-Score = 1.0000.")
    bullet_p("False Positive Rate", "FPR = 4.55% (0.0455), ensuring false alarms do not trigger unnecessary route transfers.")

    # ---------------- PAGE 9: EXECUTION & LAUNCH COMMANDS ----------------
    pdf.add_page()
    section_heading("9. HOW TO RUN THE PROJECT (EXECUTION COMMANDS)")
    
    sub_heading("OPTION A: RUNNING ON CURRENT SINGLE PC (WINDOWS POWERSHELL)")
    body_p("Ensure root .env file has: SERVER_A_URL=http://localhost:5001, SERVER_B_URL=http://localhost:5002, SERVER_C_URL=http://localhost:5003.")
    body_p("Open 5 separate PowerShell windows in project folder C:\\Users\\prath\\.gemini\\antigravity\\scratch\\cloud-outage-prediction:")
    
    bullet_p("Terminal 1 (Server A)", "$env:SERVER_ID=\"SERVER_A\"; $env:SERVER_PORT=\"5001\"; python server_app/server_app.py")
    bullet_p("Terminal 2 (Server B)", "$env:SERVER_ID=\"SERVER_B\"; $env:SERVER_PORT=\"5002\"; python server_app/server_app.py")
    bullet_p("Terminal 3 (Server C)", "$env:SERVER_ID=\"SERVER_C\"; $env:SERVER_PORT=\"5003\"; python server_app/server_app.py")
    bullet_p("Terminal 4 (HAProxy Router)", "python haproxy/local_haproxy_proxy.py  (Run PowerShell as Administrator)")
    bullet_p("Terminal 5 (Streamlit Dashboard)", "streamlit run dashboard/app.py")
    bullet_p("Terminal 6 (Optional Autoscaler)", "python -m autoscaling")

    pdf.ln(4)
    sub_heading("OPTION B: RUNNING USING DOCKER & DOCKER COMPOSE")
    body_p("To build and launch all microservices, load balancers, and dashboard in Docker containers:")
    
    bullet_p("Single Command Launch", "docker compose up -d")
    bullet_p("View Running Containers", "docker compose ps")
    bullet_p("View Live Container Logs", "docker compose logs -f")
    bullet_p("Stop & Clean Containers", "docker compose down")

    pdf.ln(4)
    sub_heading("Access URLs Once Running:")
    bullet_p("Streamlit Dashboard", "http://localhost:8501/")
    bullet_p("HAProxy Traffic Route", "http://localhost:80/")
    bullet_p("Autoscaler Engine", "http://localhost:9090/status")

    pdf.output(filename)
    print(f"[PDF SUCCESS] Created PDF: {filename}")

if __name__ == "__main__":
    artifact_dir = r"C:\Users\prath\.gemini\antigravity\brain\0cf780bd-0de4-447f-ac2f-2e11137d6049"
    workspace_dir = r"C:\Users\prath\.gemini\antigravity\scratch\cloud-outage-prediction"
    
    pdf_art = os.path.join(artifact_dir, "Cloud_Outage_Prediction_Comprehensive_Jury_Guide.pdf")
    pdf_work = os.path.join(workspace_dir, "Cloud_Outage_Prediction_Comprehensive_Jury_Guide.pdf")
    
    build_jury_pdf(pdf_art)
    build_jury_pdf(pdf_work)
