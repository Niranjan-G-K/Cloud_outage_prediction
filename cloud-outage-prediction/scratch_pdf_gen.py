import os
import sys
from fpdf import FPDF

class PDFReport(FPDF):
    def header(self):
        self.set_font("Helvetica", "B", 10)
        self.set_text_color(100, 116, 139)
        self.cell(0, 8, "CLOUD OUTAGE PREDICTION & PREVENTION - COMPETITION & PRESENTATION GUIDE", border=0, new_x="LMARGIN", new_y="NEXT", align="R")
        self.set_draw_color(226, 232, 240)
        self.line(10, 16, 200, 16)
        self.ln(4)

    def footer(self):
        self.set_y(-15)
        self.set_font("Helvetica", "I", 9)
        self.set_text_color(148, 163, 184)
        self.cell(0, 10, f"Page {self.page_no()}/{{nb}} | Confidential Project Document", align="C")

def build_pdf(filename):
    pdf = PDFReport()
    pdf.alias_nb_pages()
    pdf.set_auto_page_break(auto=True, margin=15)
    pdf.add_page()
    
    # Title Banner
    pdf.set_fill_color(30, 41, 59)
    pdf.rect(10, 20, 190, 26, style="F")
    
    pdf.set_xy(14, 23)
    pdf.set_font("Helvetica", "B", 15)
    pdf.set_text_color(248, 250, 252)
    pdf.cell(0, 8, "MASTER COMPETITION & EXHIBITION GUIDE", new_x="LMARGIN", new_y="NEXT")
    
    pdf.set_x(14)
    pdf.set_font("Helvetica", "", 10)
    pdf.set_text_color(56, 189, 248)
    pdf.cell(0, 6, "Cloud Outage Prediction & Autonomous Self-Healing Using Multi-Region Dual Twin Server", new_x="LMARGIN", new_y="NEXT")
    
    pdf.ln(12)

    def heading_1(text):
        pdf.set_font("Helvetica", "B", 12)
        pdf.set_text_color(15, 23, 42)
        pdf.set_fill_color(241, 245, 249)
        pdf.cell(0, 8, f"  {text}", fill=True, new_x="LMARGIN", new_y="NEXT")
        pdf.ln(3)

    def heading_2(text):
        pdf.set_font("Helvetica", "B", 10.5)
        pdf.set_text_color(30, 41, 59)
        pdf.cell(0, 6, text, new_x="LMARGIN", new_y="NEXT")
        pdf.ln(1)

    def body_p(text):
        pdf.set_font("Helvetica", "", 9.5)
        pdf.set_text_color(51, 65, 85)
        pdf.multi_cell(0, 5, text)
        pdf.ln(2)

    def bullet_p(bold_prefix, text):
        pdf.set_font("Helvetica", "B", 9.5)
        pdf.set_text_color(15, 23, 42)
        pdf.cell(5, 5, "-", align="R")
        pdf.cell(45, 5, f" {bold_prefix}: ")
        pdf.set_font("Helvetica", "", 9.5)
        pdf.set_text_color(51, 65, 85)
        pdf.multi_cell(0, 5, text)
        pdf.ln(1)

    # ---------------- PART 1 ----------------
    heading_1("PART 1: WHAT YOUR PROJECT DOES (START TO FINISH WORKFLOW)")
    
    body_p(
        "Your project is an AIOps + Autonomous Self-Healing Cloud Platform. It transforms traditional cloud "
        "infrastructure from reactive recovery (waiting for servers to crash and suffer downtime) into proactive "
        "prevention (predicting crashes, explaining root causes, and moving traffic before any failure occurs)."
    )
    
    heading_2("End-to-End Operational Lifecycle (8 Core Steps):")
    
    bullet_p("1. Telemetry Collection", "server_app runs Flask microservices on primary node (Server A) and twin backup nodes (Server B & C). psutil and Flask request hooks measure CPU, RAM, Disk, Latency, and Error Rates every 1 second.")
    bullet_p("2. AI Outage Engine", "A PyTorch/Keras Time-Series LSTM Neural Network processes the last 10 sequential telemetry readings as a sliding window. It outputs an Outage Risk Probability (0.00 to 1.00) predicting upcoming outages up to 20 seconds before they occur.")
    bullet_p("3. Explainable AI (SHAP)", "When risk rises, SHAP (TreeExplainer) calculates exact feature attributions (e.g., Memory Leak: +45%, CPU Stress: +32%).")
    bullet_p("4. Digital Twin Engine", "The Digital Twin engine mirrors Server A's metrics into Server B and calculates a Divergence Score. It computes metric velocity (delta/delta-t) to project metric trends into future time horizons (+10s, +20s, +30s).")
    bullet_p("5. Suitability Ranking", "The decision engine evaluates Server Suitability Scores across all candidate backup nodes based on Capacity, Health, Latency, ML Risk, and Twin Sync.")
    bullet_p("6. Proactive Failover", "When ML risk reaches >= 80.0%, the Decision Engine instructs HAProxy (http://localhost:80/) to switch user traffic to Server B before Server A actually fails. Zero dropped requests!")
    bullet_p("7. Self-Healing Loop", "Traffic is drained from Server A -> Node recovery endpoint /simulate/recover is called -> Health is polled -> Twin state is synced -> Server A returns to standby pool.")
    bullet_p("8. Horizontal Autoscaler", "RuleBasedAutoscaler dynamically evaluates multi-signal watermarks (CPU, RAM, Latency, RPS) to scale container worker replicas up/down with hysteresis deadbands and cooldown timers.")

    pdf.ln(3)

    # ---------------- PART 2 ----------------
    heading_1("PART 2: HOW TO PRESENT IN COMPETITIONS & EXHIBITIONS")
    
    heading_2("1. The 15-Second Winning Hook (Pitch to Judges):")
    body_p(
        "\"Judges, when major cloud platforms like AWS or Azure crash, companies lose millions of dollars per minute "
        "because current systems wait for a server to fail before reacting. Our project changes the game. We built a "
        "Predictive Self-Healing Cloud Platform using Digital Twins, LSTM Neural Networks, and Explainable AI. We don't "
        "wait for a crash--our system predicts server outages 20 seconds before they happen, explains why, and seamlessly "
        "transfers user traffic to a backup twin with zero downtime.\""
    )
    
    heading_2("2. The 3-Minute Live Interactive Competition Demo Flow:")
    
    bullet_p("STEP 1: Baseline State", "Open Streamlit Command Center (http://localhost:8501/). Show System Overview (Server A, B, C HEALTHY). Run live PowerShell cURL stream to show response header: Served By: SERVER_A (Port: 5001).")
    bullet_p("STEP 2: Trigger Workload", "Click 'Inject CPU Stress' or 'Inject RAM Leak'. Show Live Metric Analytics: Watch CPU and Memory usage spike on Server A. Show Digital Twin Divergence Score rising.")
    bullet_p("STEP 3: Show AI & Failover", "Switch to ML Prediction & SHAP: Risk Gauge rises to 85% (CRITICAL). SHAP Chart points out Memory Usage as 82% cause. Active blue border moves to Server B before Server A crashes! PowerShell stream confirms: Served By: SERVER_B (Port: 5002) with 0 dropped requests.")
    bullet_p("STEP 4: Healing & Autoscaling", "Navigate to NOC Incident Feed & Self-Healing: Show automated recovery timeline. Navigate to Horizontal Autoscaling: Show real-time watermark gauges, discovered worker replicas, and dynamic scale transitions.")

    pdf.ln(2)
    heading_2("3. Handling Tough Questions from Competition Judges:")
    
    bullet_p("Q: Why LSTM over rules?", "Threshold rules are reactive and trigger too late when CPU is already 95%. LSTMs analyze the sequential rate of change over 10 readings, detecting memory leaks 15-20 seconds before failure occurs.")
    bullet_p("Q: What does Twin do?", "The Digital Twin is a real-time operational state mirror running on backup hardware. It computes metric divergence, runs +30s trend forecasting, and performs What-If simulations.")
    bullet_p("Q: Are metrics real?", "100% real host OS metrics read via psutil (CPU, RAM, Disk). Fault workloads execute real multi-threaded process calculations. Custom X-Served-By HTTP headers verify real network responses.")
    bullet_p("Q: How is it Multi-Region?", "Server A runs on PC 1 (Primary Region), while Server B & C run on PC 2 (Secondary Region at IP 10.38.110.19) over Wi-Fi network.")

    pdf.ln(3)

    # ---------------- PART 3 ----------------
    heading_1("PART 3: TITLE SUITABILITY ANALYSIS & VERDICT")
    
    heading_2("Target Title: \"Cloud Outage Prediction and Detection Using Multi-Region Dual Twin Server\"")
    
    pdf.set_font("Helvetica", "B", 10.5)
    pdf.set_text_color(16, 185, 129)
    pdf.cell(0, 6, "VERDICT: PERFECT FIT (10 / 10 MATCH)", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(1)
    
    bullet_p("Cloud Outage Prediction", "PyTorch/Keras LSTM Neural Network + Random Forest Classifier + SHAP Explainability predicting outage risk >= 80% with Estimated Time-to-Failure (TTF).")
    bullet_p("Multi-Region", "Distributed node architecture across physical network endpoints: Primary Server A on PC 1 (localhost:5001) and Backup Twin Nodes Server B & C on PC 2 (10.38.110.19:5002/5003) connected over Wi-Fi.")
    bullet_p("Dual Twin Server", "Digital Twin Engine (digital_twin/twin_engine.py) maintaining a software state mirror between Server A and Server B, computing real-time Divergence Scores, +30s Trend Forecasting, and What-If Simulations.")
    bullet_p("Outage Prevention", "HAProxy Ingress Proxy dynamically switching user traffic to Server B before failure occurs, followed by Automated Self-Healing Remediation.")

    pdf.ln(3)
    heading_2("Recommended Title Enhancement for Competition Entry:")
    body_p(
        "\"Cloud Outage Prediction, Prevention and Autonomous Self-Healing Using Multi-Region Dual Twin Server Architecture\"\n"
        "(This title explicitly highlights that your system doesn't just detect outages--it prevents them automatically!)."
    )

    pdf.output(filename)
    print(f"[PDF] Successfully created: {filename}")

if __name__ == "__main__":
    artifact_dir = r"C:\Users\prath\.gemini\antigravity\brain\0cf780bd-0de4-447f-ac2f-2e11137d6049"
    workspace_dir = r"C:\Users\prath\.gemini\antigravity\scratch\cloud-outage-prediction"
    
    pdf_art = os.path.join(artifact_dir, "Cloud_Outage_Prediction_Project_Guide.pdf")
    pdf_work = os.path.join(workspace_dir, "Cloud_Outage_Prediction_Project_Guide.pdf")
    
    build_pdf(pdf_art)
    build_pdf(pdf_work)
