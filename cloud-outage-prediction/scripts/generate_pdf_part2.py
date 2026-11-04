import os
import sys
from fpdf import FPDF

def clean_str(s):
    if not isinstance(s, str):
        return str(s)
    rep = {
        '\u2014': '--', '\u2013': '-', '\u2018': "'", '\u2019': "'",
        '\u201c': '"', '\u201d': '"', '\u2022': '*', '—': '--', '–': '-',
        '“': '"', '”': '"', '’': "'", '‘': "'", '≥': '>=', '≤': '<=', '±': '+/-'
    }
    for k, v in rep.items():
        s = s.replace(k, v)
    return s.encode('latin-1', 'replace').decode('latin-1')

class TechGuidePDF(FPDF):
    def __init__(self, title_text, subtitle_text):
        super().__init__(orientation='P', unit='mm', format='A4')
        self.title_text = clean_str(title_text)
        self.subtitle_text = clean_str(subtitle_text)
        self.set_auto_page_break(auto=True, margin=15)
        self.set_margins(15, 15, 15)

    def header(self):
        self.set_font('Helvetica', 'B', 8)
        self.set_text_color(100, 116, 139)
        self.cell(0, 5, self.title_text.upper(), border=0, align='L')
        self.cell(0, 5, "TECHNICAL INTERVIEW MASTER GUIDE", border=0, align='R')
        self.ln(6)
        self.set_draw_color(226, 232, 240)
        self.set_line_width(0.3)
        self.line(15, self.get_y(), 195, self.get_y())
        self.ln(4)

    def footer(self):
        self.set_y(-12)
        self.set_font('Helvetica', 'I', 8)
        self.set_text_color(148, 163, 184)
        self.line(15, self.get_y() - 2, 195, self.get_y() - 2)
        self.cell(0, 8, f"Cloud Outage Prediction & Autonomous Failover System  |  Page {self.page_no()}", border=0, align='C')

    def chapter_title(self, num, title):
        title = clean_str(title)
        self.set_font('Helvetica', 'B', 14)
        self.set_text_color(15, 23, 42)
        self.set_fill_color(241, 245, 249)
        self.cell(0, 9, f"  STAGE {num}: {title.upper()}", border='L', fill=True, align='L')
        self.ln(11)

    def section_title(self, title):
        title = clean_str(title)
        self.set_font('Helvetica', 'B', 11)
        self.set_text_color(30, 58, 138)
        self.cell(0, 6, title, border=0, align='L')
        self.ln(7)

    def subsection_title(self, title):
        title = clean_str(title)
        self.set_font('Helvetica', 'B', 9.5)
        self.set_text_color(51, 65, 85)
        self.cell(0, 5, title, border=0, align='L')
        self.ln(6)

    def body_text(self, text):
        text = clean_str(text)
        self.set_font('Helvetica', '', 8.5)
        self.set_text_color(30, 41, 59)
        self.multi_cell(0, 4.2, text)
        self.ln(2.5)

    def bullet_point(self, bold_prefix, text):
        bold_prefix = clean_str(bold_prefix)
        text = clean_str(text)
        self.set_font('Helvetica', 'B', 8.5)
        self.set_text_color(30, 41, 59)
        self.write(4.2, f"  * {bold_prefix}: ")
        self.set_font('Helvetica', '', 8.5)
        self.write(4.2, f"{text}\n")
        self.ln(1)

    def callout_box(self, title, text, bg_color=(238, 242, 255), border_color=(99, 102, 241)):
        title = clean_str(title)
        text = clean_str(text)
        self.set_fill_color(*bg_color)
        self.set_draw_color(*border_color)
        self.set_line_width(0.4)
        self.set_font('Helvetica', 'B', 8.5)
        self.set_text_color(*border_color)
        self.cell(0, 5, f"   [KEY TAKEAWAY] {title}", border='LTR', fill=True)
        self.ln(5)
        self.set_font('Helvetica', '', 8)
        self.set_text_color(30, 41, 59)
        self.multi_cell(0, 4, f"   {text}", border='LBR', fill=True)
        self.ln(3)

    def code_block(self, code_text):
        code_text = clean_str(code_text)
        self.set_fill_color(15, 23, 42)
        self.set_text_color(226, 232, 240)
        self.set_font('Courier', '', 7.5)
        lines = code_text.strip().split('\n')
        h = len(lines) * 3.8 + 4
        if self.get_y() + h > 280:
            self.add_page()
        self.rect(15, self.get_y(), 180, h, style='F')
        self.set_xy(18, self.get_y() + 2)
        for line in lines:
            self.cell(0, 3.8, line)
            self.ln(3.8)
            self.set_x(18)
        self.ln(4)
        self.set_text_color(30, 41, 59)

def build_pdf_part2(output_path):
    pdf = TechGuidePDF(
        "Stages 6 to 10: Explainability, HAProxy, Codebase & Viva Mastery",
        "Intelligent Cloud Outage Detection and Prediction System"
    )
    pdf.add_page()
    
    # Cover Header
    pdf.set_fill_color(15, 23, 42)
    pdf.rect(15, 15, 180, 28, style='F')
    pdf.set_xy(20, 18)
    pdf.set_font('Helvetica', 'B', 15)
    pdf.set_text_color(255, 255, 255)
    pdf.cell(0, 7, "INTELLIGENT CLOUD OUTAGE PREDICTION SYSTEM")
    pdf.ln(8)
    pdf.set_x(20)
    pdf.set_font('Helvetica', '', 9.5)
    pdf.set_text_color(148, 163, 184)
    pdf.cell(0, 5, "Technical Interview & Viva Master Guide - Part 2 (Stages 6 to 10)")
    pdf.ln(18)

    # -------------------------------------------------------------
    # STAGE 6
    # -------------------------------------------------------------
    pdf.chapter_title(6, "SHAP & Model Explainability (XAI)")
    
    pdf.section_title("6.1 Why ML Models are Black Boxes")
    pdf.body_text(
        "Modern deep neural networks (such as LSTMs with stacked recurrence and non-linear tanh activations) "
        "contain thousands of internal weights. When the model outputs 'Outage Risk = 0.88', an on-call Site Reliability Engineer (SRE) "
        "is left in the dark: Was this caused by a memory leak? A CPU crypto-mining spike? A database connection timeout? "
        "Without explainability, engineers do not trust the model and cannot take informed remediation action."
    )

    pdf.section_title("6.2 What is SHAP (SHapley Additive exPlanations)?")
    pdf.body_text(
        "SHAP is grounded in cooperative game theory (originally developed by Nobel laureate Lloyd Shapley). "
        "In our system, the 'game' is predicting server outage risk, and the 'players' are the individual telemetry features: "
        "CPU Utilization, Memory Usage, Request Latency, and Error Rate. "
        "SHAP calculates the marginal contribution of each metric across all possible feature coalitions to determine "
        "exactly how much each metric pushed the prediction above or below the baseline healthy risk."
    )

    pdf.callout_box(
        "Illustrative SHAP Attribution Breakdown",
        "Base Model Risk (Baseline Healthy State): 0.12 (12%)\n"
        "  + Latency Surge (+140ms over normal):    +0.42  (Pushed risk up by 42%)\n"
        "  + Memory Creep (+39% RAM saturation):    +0.31  (Pushed risk up by 31%)\n"
        "  + CPU Spike (+39% compute utilization):   +0.05  (Pushed risk up by 5%)\n"
        "  - Error Rate (Still 0.0% HTTP 5xx errors): -0.02  (Pulled risk down by 2%)\n"
        "Final Predicted Probability: 0.88 (88% Outage Risk)\n"
        "Diagnostic Action: SRE investigates database query latency and memory leaks, not network error bursts."
    )

    pdf.section_title("6.3 How SREs Use SHAP for Root-Cause Triage")
    pdf.bullet_point("Memory Leak Triage", "If SHAP indicates Memory is the dominant positive contributor (+0.45) while CPU is flat (+0.03), the engineer knows the root cause is an application memory leak (OOM risk), directing them to heap dumps rather than scaling CPU cores.")
    pdf.bullet_point("Thread Lock / Database Bottleneck", "If Latency is dominant (+0.50) while CPU is low (20%), the issue is an upstream lock or connection pool exhaustion, saving hours of wasted investigation.")
    pdf.bullet_point("Implementation Status in Code", "Integrated in the dashboard/shared and ml_engine modules. Renders visual waterfall and bar charts showing real-time feature importance per evaluation cycle.")

    # -------------------------------------------------------------
    # STAGE 7
    # -------------------------------------------------------------
    pdf.add_page()
    pdf.chapter_title(7, "The Digital Twin Architecture & Divergence Scoring")
    
    pdf.section_title("7.1 What is a Digital Twin in Cloud Infrastructure?")
    pdf.body_text(
        "A Digital Twin is a real-time software simulation or mathematical model of the physical/virtual system that mirrors "
        "its expected behavior based on known operating principles. While an ordinary dashboard merely reflects what is happening right now, "
        "a Digital Twin constantly asks: 'Given current workload and historical physics, what SHOULD the system look like right now?'"
    )

    pdf.section_title("7.2 Expected State vs. Actual State & Divergence Score")
    pdf.bullet_point("Expected Baseline State", "A mathematical baseline computed from healthy operating regimes. For instance, at 50 requests/sec, Server A is expected to consume ~45% CPU, 55% RAM, and deliver 40ms average response latency.")
    pdf.bullet_point("Actual Observed State", "Live telemetry captured from Server A: 50 requests/sec, but consuming 85% RAM and delivering 185ms latency.")
    pdf.bullet_point("Divergence Score (D_score)", "A normalized distance metric (Euclidean/Mahalanobis norm) quantifying behavioral drift: D = sqrt( sum( (Actual_i - Expected_i)^2 / sigma_i^2 ) ).")

    pdf.callout_box(
        "Why Digital Twin Complements the LSTM Model",
        "Statistical LSTMs are sensitive to temporal sequence patterns they have seen before during training. "
        "However, a novel failure mode (a 'zero-day' infrastructure bug) might present unfamiliar shapes to the neural network. "
        "The Digital Twin acts as an orthogonal safety validator: regardless of whether the LSTM recognizes the pattern, "
        "if the system's actual behavior diverges drastically from expected baseline physics (Divergence > 0.75), "
        "an anomaly is flagged immediately, providing defense-in-depth."
    )

    pdf.section_title("7.3 Implementation Reality in Your Project")
    pdf.body_text(
        "In your codebase, the Digital Twin is implemented as a deterministic behavioral baseline engine within the Streamlit "
        "Command Center. It compares incoming node metrics against calibrated polynomial baseline functions of load vs latency/RAM. "
        "When the divergence score crosses critical thresholds, it highlights system anomaly alerts alongside the LSTM confidence gauges."
    )

    # -------------------------------------------------------------
    # STAGE 8
    # -------------------------------------------------------------
    pdf.add_page()
    pdf.chapter_title(8, "HAProxy & Automated Failover Mechanics")
    
    pdf.section_title("8.1 Load Balancing & Reverse Proxy Fundamentals")
    pdf.bullet_point("Reverse Proxy", "An intermediary server that sits between external clients and backend servers, intercepting client requests, enforcing security/SSL, and routing them to appropriate internal nodes.")
    pdf.bullet_point("Load Balancer", "A reverse proxy that distributes incoming network traffic across multiple backend servers to maximize throughput, minimize response time, and avoid overloading any single resource.")
    pdf.bullet_point("HAProxy (High Availability Proxy)", "An industry-standard, ultra-fast, event-driven HTTP/TCP load balancer capable of handling tens of thousands of concurrent connections with sub-millisecond overhead.")

    pdf.section_title("8.2 The 'backup' Directive in HAProxy Configuration")
    pdf.body_text("Examining your actual configuration in haproxy/haproxy.cfg:")
    haproxy_cfg_snippet = (
        "backend servers_backend\n"
        "    mode http\n"
        "    balance roundrobin\n"
        "    server server_a server_a:5001 check inter 1000ms fall 2 rise 2\n"
        "    server server_b server_b:5002 check inter 1000ms fall 2 rise 2 backup\n"
        "    server server_c server_c:5003 check inter 1000ms fall 2 rise 2 backup"
    )
    pdf.code_block(haproxy_cfg_snippet)
    pdf.bullet_point("Primary vs. Backup Mechanics", "Under normal operations, HAProxy sends 100% of incoming user requests to server_a. Servers B and C are designated with the 'backup' flag. As long as at least one non-backup server is UP, backup servers receive ZERO user requests. They sit in warm standby.")
    pdf.bullet_point("Health Check Parameters", "HAProxy pings GET /health every 1000ms. If a server fails 2 consecutive checks ('fall 2'), HAProxy marks it DOWN. If it succeeds 2 consecutive checks ('rise 2'), it marks it UP.")

    pdf.section_title("8.3 Reactive vs. Predictive Failover: The Critical Contrast")
    pdf.bullet_point("Scenario A: Reactive Failover (Traditional)", "1. Server A suffers catastrophic memory exhaustion and crashes hard.\n2. In-flight client requests are abruptly aborted (HTTP 502/504 Bad Gateway).\n3. HAProxy's health check fails twice (2000ms elapsed downtime).\n4. HAProxy marks Server A DOWN and starts routing new requests to Server B.\nResult: 2-3 seconds of user-visible failure and dropped shopping carts.")
    pdf.bullet_point("Scenario B: Predictive Failover (Your Project)", "1. At 10:03 AM, Server A is still healthy and returning HTTP 200.\n2. The LSTM model detects latency and memory escalation, calculating an 87.5% crash probability.\n3. The Failover Controller issues a runtime API command to HAProxy to switch the active backend to Server B.\n4. All new port 80 requests seamlessly flow to Server B (confirmed by X-Served-By: SERVER_B).\n5. Server A request count freezes; zero dropped requests; zero user-visible downtime.")

    pdf.section_title("8.4 Critical Production Edge Cases & Architectural Defense")
    pdf.bullet_point("In-Flight Requests", "Requests currently being processed by Server A during failover are allowed to complete gracefully via HTTP connection draining (TCP FIN handoff). HAProxy stops sending NEW connections to Server A.")
    pdf.bullet_point("Flapping & Hysteresis Prevention", "Rapid switching back and forth ('flapping') burns resources and destabilizes caches. The Failover Controller implements a cooldown timer (30-60 seconds) and requires 5 consecutive healthy evaluation cycles before allowing failback.")
    pdf.bullet_point("Double Failure (Server A and B Down)", "If Server B also degrades, HAProxy's automated cascading fallback activates Server C (the emergency node), ensuring tertiary resilience.")
    pdf.bullet_point("Is HAProxy a Single Point of Failure (SPOF)?", "In this local prototype, yes (single container). In an enterprise production deployment, high availability is achieved by deploying redundant HAProxy instances sharing a Virtual IP (VIP) managed by Keepalived using VRRP (Virtual Router Redundancy Protocol) or AWS Network Load Balancer (NLB) in front.")
    pdf.bullet_point("Remediation Engine", "Failing over traffic only shifts the load; it does not repair the broken node! Your project features an autonomous remediation engine that isolates Server A, clears memory caches, terminates rogue stress threads, and verifies stability before permitting failback.")

    # -------------------------------------------------------------
    # STAGE 9
    # -------------------------------------------------------------
    pdf.add_page()
    pdf.chapter_title(9, "Complete Project Codebase & Directory Structure")
    
    pdf.section_title("9.1 Project Directory Map")
    tree_text = (
        "cloud-outage-prediction/\n"
        "|-- docker-compose.yml              # Multi-container orchestration (A, B, C, HAProxy, UI)\n"
        "|-- server_app/                     # Microservice Backend\n"
        "|   |-- server_app.py               # Flask microservice (Port 5001/5002/5003), /api/metrics\n"
        "|   |-- Dockerfile                  # Lightweight Python 3.10 slim container specification\n"
        "|-- haproxy/\n"
        "|   |-- haproxy.cfg                 # Reverse proxy rules, health checks, primary & backup pools\n"
        "|-- failover/\n"
        "|   |-- failover_controller.py      # Telemetry scraping, risk evaluation, HAProxy dynamic switch\n"
        "|-- remediation/\n"
        "|   |-- remediation_engine.py       # Self-healing engine (stress reset, memory purge, recovery)\n"
        "|-- ml_engine/\n"
        "|   |-- model_inference.py          # PyTorch LSTM inference, sliding window, scaling\n"
        "|   |-- shap_explainer.py           # Kernel/Tree SHAP explainer for real-time feature attribution\n"
        "|-- dashboard/\n"
        "|   |-- app.py                      # Streamlit Command Center (Health, Gauges, Live Control)\n"
        "|   |-- shared/data_fetch.py        # Centralized REST data fetcher and PDF/CSV proof generator\n"
        "|-- scripts/\n"
        "|   |-- run_predictive_demo.py      # Automated 6-stage end-to-end live proof execution scenario\n"
        "|   |-- train_lstm.py               # Time-series sequence generator and LSTM training pipeline\n"
        "|-- logs/proof_logs/                # Downloadable, timestamped audit proof logs (CSV and PDF)"
    )
    pdf.code_block(tree_text)

    pdf.section_title("9.2 File-by-File Technical Deep Dive")
    
    files_detail = [
        ("server_app/server_app.py", "Flask HTTP microservice running on each backend node (ports 5001, 5002, 5003). Exposes endpoints: '/' (business logic with X-Served-By header), '/health' (readiness probe), '/api/metrics' (CPU, RAM, latency, total requests), and stress test endpoints ('/stress/cpu', '/stress/latency', '/simulate/outage', '/simulate/recover'). Called by HAProxy, Clients, and Controller."),
        ("haproxy/haproxy.cfg", "Declares 'frontend http_front' on port 80 and stats on port 8404. Routes traffic to 'backend servers_backend' using balance roundrobin. Configures server_a as active and server_b/c as backup nodes with health checks. Called by Docker engine on startup."),
        ("failover/failover_controller.py", "Core automation daemon. Implements class FailoverController. Runs continuous loop every 1.2s: polls /api/metrics from all nodes, pushes to 10-step FIFO buffer, calls ML inference, evaluates 0.80 risk threshold, and triggers proactive HAProxy routing reconfigurations. Coordinates with remediation_engine."),
        ("remediation/remediation_engine.py", "Self-healing subsystem. Implements RemediationEngine. Monitors quarantined nodes, issues recovery REST calls (/simulate/recover, /stress/reset), monitors health during a 30s cooldown phase, and signals safe failback eligibility to the controller."),
        ("scripts/run_predictive_demo.py", "Automated demonstration harness. Executes an end-to-end 6-step scenario: sends 100 baseline requests to Server A -> applies escalating CPU/latency stress -> reaches 87.5% risk -> executes predictive failover to Server B while Server A still responds -> verifies X-Served-By: SERVER_B -> generates timestamped proof PDF & CSV."),
        ("dashboard/app.py", "Streamlit Command Center. Renders live system health cards, real-time metric graphs, ML risk probability dials, SHAP feature importance charts, manual stress injection controls, and instant proof report download buttons.")
    ]

    for fname, fdesc in files_detail:
        pdf.subsection_title(f"- {fname}")
        pdf.body_text(fdesc)

    # -------------------------------------------------------------
    # STAGE 10
    # -------------------------------------------------------------
    pdf.add_page()
    pdf.chapter_title(10, "Top Interview Q&A, Trick Questions & Defense")
    
    pdf.section_title("10.1 Essential Technical Interview Questions & High-Scoring Answers")

    qas = [
        ("Q1: How do you prove that failover occurred BEFORE failure rather than AFTER?",
         "We prove this through our timestamped audit logs and HTTP headers. During Step 3 of our demo, when the ML model predicted an 87.5% outage probability, Server A was still returning HTTP 200 on its /health endpoint. The Failover Controller switched traffic immediately. Subsequent client requests returned 'X-Served-By: SERVER_B', while Server A's request count froze at exactly 100. The transition occurred while Server A was still reachable, proving zero dropped requests."),
        ("Q2: Why did you choose an LSTM over a Random Forest or simple Gradient Boosting?",
         "Server degradation is inherently sequential and temporal. A static snapshot of 80% CPU doesn't tell you if CPU is dropping from 95% (recovering) or climbing rapidly from 40% (deadlock). LSTMs maintain hidden state vectors that model the rate of change (acceleration slope) across multiple interacting metrics over time. Standard classifiers treat time steps as independent observations, losing critical temporal context."),
        ("Q3: What happens to in-flight requests during predictive failover?",
         "HAProxy handles this cleanly through connection draining. When HAProxy is instructed to switch active traffic, it stops sending NEW TCP SYN connections to the degraded server. Existing established connections are allowed to complete their responses within a graceful timeout before the backend is fully quarantined."),
        ("Q4: What is the cost of a False Positive in your system?",
         "If the ML model predicts an outage that would not have happened, the system executes a failover to Server B. Because Server B is a fully warmed replica with identical data connectivity, the user experiences no degradation—merely a seamless handoff. The cost of a false positive is negligible compared to the catastrophic cost of a false negative (unmitigated downtime)."),
        ("Q5: What is your exact personal contribution to this project?",
         "I designed the end-to-end multi-tier architecture, configured HAProxy reverse proxy rules with dynamic runtime failover, developed the Flask microservice with internal telemetry instrumentation, implemented the asynchronous background failover controller with sliding sequence buffers, built the automated self-healing remediation engine, and created the Streamlit Command Center with live audit proof generation.")
    ]

    for q, a in qas:
        pdf.subsection_title(q)
        pdf.body_text(a)
        pdf.ln(1)

    pdf.callout_box(
        "Final Interview Advice: How to Stand Out",
        "1. Always emphasize the architectural separation between the DATA PLANE (high-speed client traffic) and CONTROL PLANE (asynchronous ML monitoring).\n"
        "2. Be honest about edge cases: acknowledge single points of failure (like HAProxy in local dev) and explain how Keepalived/VRRP solves it in production.\n"
        "3. Focus on business value: connect technical metrics (latency, memory slope) directly to revenue protection and SLA compliance."
    )

    pdf.output(output_path)
    print(f"[SUCCESS] Generated Part 2 PDF: {output_path}")

if __name__ == "__main__":
    out = os.path.abspath(r"C:\Users\prath\OneDrive\Desktop\cloud-outage-prediction\Stage_6_to_10_Comprehensive_Mentor_Guide.pdf")
    build_pdf_part2(out)
