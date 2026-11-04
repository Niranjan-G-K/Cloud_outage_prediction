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
        # Draw background rectangle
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

def build_pdf_part1(output_path):
    pdf = TechGuidePDF(
        "Stages 1 to 5: Core Concepts, Architecture & ML Pipeline",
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
    pdf.cell(0, 5, "Technical Interview & Viva Master Guide - Part 1 (Stages 1 to 5)")
    pdf.ln(18)

    # -------------------------------------------------------------
    # STAGE 1
    # -------------------------------------------------------------
    pdf.chapter_title(1, "Project Fundamentals & Elevator Pitch")
    
    pdf.section_title("1.1 Core Cloud Computing Concepts")
    pdf.bullet_point("Cloud Computing", "On-demand delivery of compute power, database storage, and applications over the Internet via pay-as-you-go pricing (e.g., AWS EC2, GCP Compute Engine, Azure VMs).")
    pdf.bullet_point("Cloud Server", "A virtualized computing instance (VM or container) executing an operating system and application code, provisioned with dedicated virtual CPUs (vCPU), RAM, and network interfaces.")
    pdf.bullet_point("Cloud Outage", "A period of unresponsiveness or severe degradation where servers fail to process incoming client requests, resulting in HTTP 502/503/504 errors, broken user sessions, and business stoppage.")
    pdf.bullet_point("Root Causes of Outages", "Sudden traffic surges (thundering herd), gradual memory leaks (out-of-memory kernel kills), cascading thread starvation, database connection pool exhaustion, and unhandled software exceptions.")
    pdf.bullet_point("Impact of Outages", "Companies suffer immense revenue losses (Amazon estimates $1M+ per minute of downtime), catastrophic brand reputation damage, contractual SLA penalty violations, and lost customer trust.")

    pdf.section_title("1.2 The Core Problem: Why Standard Monitoring Is Not Enough")
    pdf.body_text(
        "Traditional enterprise monitoring tools (Datadog, Nagios, standard Prometheus alerts) operate REACTIVELY. "
        "They poll a server via heartbeats (e.g., every 5 to 30 seconds). By the time an alert triggers ('Server A is DOWN - HTTP 500/Timeout'), "
        "the server has ALREADY crashed. Hundreds or thousands of active customer checkout transactions, API calls, and in-flight TCP sessions are abruptly severed. "
        "The failover happens after customers experience failures."
    )
    
    pdf.callout_box(
        "Outage Detection vs. Outage Prediction",
        "DETECTION is Reactive: 'Server A has crashed at 10:04 AM. Alerting on-call engineer.' (Damage is already done).\n"
        "PREDICTION is Proactive: 'Server A CPU slope and latency progression indicate an 87.5% crash probability in 90 seconds. "
        "Rerouting traffic to Server B NOW while Server A is still healthy and processing.' (Zero user-visible downtime)."
    )

    pdf.section_title("1.3 Real-World Scenario: Flash-Sale E-Commerce Outage")
    pdf.body_text(
        "Consider an e-commerce platform during a flash sale. At 10:00 AM, traffic triples. "
        "Server A handles requests, but an unoptimized database query leaks 50MB of RAM per minute. "
        "By 10:02 AM, memory pressure forces the OS into aggressive swapping; latency climbs from 40ms to 95ms. "
        "At 10:03 AM, CPU hits 84%, and memory reaches 89%. Server A is still returning HTTP 200 (health check passes). "
        "At 10:04 AM, the Linux Out-Of-Memory (OOM) killer terminates the Flask process. Traditional monitors notice at 10:04:15. "
        "In our system, the LSTM model triggers failover at 10:03 AM. Traffic transitions smoothly to Server B before the crash occurs."
    )

    pdf.section_title("1.4 Pitching Your Project in an Interview")
    pdf.bullet_point("1-Sentence Pitch", "An AI-powered cloud reliability platform that predicts imminent server outages using LSTM time-series telemetry and autonomously redirects live traffic through HAProxy before failures impact users.")
    pdf.bullet_point("30-Second Pitch", "In high-scale cloud systems, reactive failover means customers experience timeouts before backup servers take over. My project builds an intelligent proactive reliability system. It continuously ingests micro-telemetry (CPU, memory, latency, and error trends), feeds them into a sequence-trained LSTM model, and upon predicting a failure probability above 80%, commands HAProxy to switch live traffic to a warm standby node. This prevents downtime entirely rather than just reacting to it.")
    pdf.bullet_point("1-Minute Pitch", "Traditional cloud load balancers only failover after health checks fail, resulting in dropped requests. I built an end-to-end Intelligent Cloud Outage Detection and Prediction System using Python, Flask, HAProxy, and PyTorch. The architecture runs three containerized backend nodes: Server A as primary, Server B as backup, and Server C for emergency fallback. A failover controller scrapes real-time telemetry every 1.2 seconds. Instead of simple static thresholds, an LSTM model evaluates the 10-step sequence of multi-metric degradation. When failure risk crosses 80%, the controller updates HAProxy dynamically, routing incoming requests to Server B while Server A is still reachable. An automated remediation engine then quarantines and heals Server A before safely reintroducing it.")
    pdf.bullet_point("2-Minute Deep Technical Pitch", "My project addresses the fundamental limitation of reactive cloud infrastructure: Mean Time To Detect (MTTD). In production, complex outages are preceded by subtle multivariate degradation patterns—such as memory saturation coupled with queuing latency spikes—that static threshold rules miss until it's too late. I designed and deployed a microservice architecture orchestrated with Docker. HAProxy acts as the high-performance ingress reverse proxy with primary and backup server pools. Behind it, Flask microservices export real-time system metrics. A background failover controller evaluates rolling time-series windows through a calibrated ML pipeline. When an outage pattern is recognized with >=80% probability, the controller issues proactive routing directives to HAProxy, verified via X-Served-By headers. Simultaneously, a SHAP explainability engine pinpoints the root-cause metrics, a Digital Twin divergence tracker highlights deviations from healthy baseline physics, and a self-healing remediation engine drains, cools down, and resets the degraded node. The entire lifecycle is governed through an interactive Streamlit Command Center.")

    # -------------------------------------------------------------
    # STAGE 2
    # -------------------------------------------------------------
    pdf.add_page()
    pdf.chapter_title(2, "Complete System Architecture & Implementation Reality")
    
    pdf.section_title("2.1 High-Level Architectural Flow")
    arch_ascii = (
        "+-----------------------------------------------------------------------------------------+\n"
        "|                                CLIENT TRAFFIC (Browser / curl / Load Test)              |\n"
        "+-----------------------------------------------------------------------------------------+\n"
        "                                              | (Port 80 HTTP Requests)\n"
        "                                              v\n"
        "+-----------------------------------------------------------------------------------------+\n"
        "|                          HAPROXY REVERSE PROXY & LOAD BALANCER                           |\n"
        "|   - Port 80: Ingress Traffic Router  |  Port 8404: HAProxy Runtime API & Statistics     |\n"
        "|   - server_a: Primary Node           |  server_b: Backup Node  |  server_c: Emergency   |\n"
        "+-----------------------------------------------------------------------------------------+\n"
        "           | (Primary: 100% Traffic)        | (Standby: 0% Normal)       | (Standby: 0%)\n"
        "           v                                v                            v\n"
        "+---------------------+          +---------------------+       +---------------------+\n"
        "| SERVER A (Port 5001)|          | SERVER B (Port 5002)|       | SERVER C (Port 5003)|\n"
        "| Role: PRIMARY       |          | Role: BACKUP        |       | Role: EMERGENCY     |\n"
        "| Telemetry: /api/... |          | Telemetry: /api/... |       | Telemetry: /api/... |\n"
        "+---------------------+          +---------------------+       +---------------------+\n"
        "           |                                |                            |\n"
        "           +--------------------------------+----------------------------+\n"
        "                                            | (Scrapes Telemetry every 1.2s)\n"
        "                                            v\n"
        "+-----------------------------------------------------------------------------------------+\n"
        "|                     INTELLIGENT FAILOVER CONTROLLER & ML ENGINE                          |\n"
        "|  1. Ingests Multi-Metric Time Series   --> 2. Sequence Windowing (10 timesteps)         |\n"
        "|  3. LSTM Outage Risk Inference (0..1)  --> 4. SHAP Feature Attribution (Root Cause)     |\n"
        "|  5. Digital Twin Divergence Score      --> 6. Predictive Decision Rules (Risk >= 0.80)  |\n"
        "+-----------------------------------------------------------------------------------------+\n"
        "                   |                                             |\n"
        "   (Triggers Failover via HAProxy API)               (Triggers Quarantine & Repair)\n"
        "                   v                                             v\n"
        "+--------------------------------------+     +--------------------------------------------+\n"
        "| HAProxy: Traffic Switch -> Server B  |     | Remediation Engine: Purge RAM & Cool Down  |\n"
        "+--------------------------------------+     +--------------------------------------------+\n"
        "                   |                                             |\n"
        "                   +---------------------------------------------+\n"
        "                                            |\n"
        "                                            v\n"
        "+-----------------------------------------------------------------------------------------+\n"
        "|                 STREAMLIT COMMAND CENTER DASHBOARD (Port 8501)                          |\n"
        "|  - Real-time Health Matrix   - ML Risk Gauges   - SHAP Waterfall   - Live Demo Trigger  |\n"
        "+-----------------------------------------------------------------------------------------+"
    )
    pdf.code_block(arch_ascii)

    pdf.section_title("2.2 Deep Component Breakdown & Code Reality")
    pdf.body_text("Every component in the architecture has a distinct operational role and status in your codebase:")

    components = [
        ("HAProxy Load Balancer", "High-performance TCP/HTTP proxy balancing ingress traffic.", "Without it, clients must connect directly to IP addresses; no automatic routing or failover.", "Client HTTP on port 80; control commands on port 8404.", "Proxied HTTP responses with X-Served-By header.", "Clients, Server A/B/C, Failover Controller.", "FULLY IMPLEMENTED (haproxy/haproxy.cfg, Docker container haproxy_lb)."),
        ("Server A (Primary)", "Production Flask microservice serving core business workloads.", "Without it, no application service exists.", "HTTP requests, load stress test parameters.", "HTTP 200 application data + real-time /api/metrics.", "HAProxy (traffic), Controller (telemetry).", "FULLY IMPLEMENTED (server_app/server_app.py on port 5001)."),
        ("Server B (Backup)", "Hot standby replica pre-warmed to accept instantaneous failover.", "Without it, if Server A degrades, the entire platform goes offline.", "Standby health probes; active HTTP traffic during failover.", "HTTP 200 data + /api/metrics.", "HAProxy, Controller.", "FULLY IMPLEMENTED (server_app/server_app.py on port 5002)."),
        ("Server C (Emergency)", "Tertiary emergency failover node for catastrophic double-failure scenarios.", "Without it, simultaneous degradation of A and B causes total blackouts.", "Standby health checks; emergency traffic spillover.", "HTTP 200 data + /api/metrics.", "HAProxy, Controller.", "FULLY IMPLEMENTED (server_app/server_app.py on port 5003)."),
        ("Failover Controller", "Central brain polling telemetry, evaluating risk, and executing switches.", "Without it, metrics are collected but no automated action is taken.", "JSON telemetry from /api/metrics endpoints across all nodes.", "Routing switch orders to HAProxy; remediation signals.", "Server nodes, HAProxy API, ML engine, Dashboard.", "FULLY IMPLEMENTED (failover/failover_controller.py)."),
        ("LSTM ML Model", "Deep learning sequence model predicting outage risk from temporal curves.", "Without it, system relies purely on static thresholds (high false positives).", "Normalized 10-step temporal window of 4 telemetry features.", "Continuous outage probability score between 0.0 and 1.0.", "Called by Failover Controller; feeds Streamlit UI.", "IMPLEMENTED (scripts/train_lstm.py + ml_engine inference module)."),
        ("SHAP Explainability", "Game-theoretic feature attribution explaining WHY the model flagged risk.", "Without it, SREs see high risk but don't know if CPU, RAM, or Latency caused it.", "Model weights and current sequence input vectors.", "Feature attribution values (e.g., Latency +42%, CPU +31%).", "ML Model, Streamlit Explainability tab.", "IMPLEMENTED (SHAP integration in dashboard and ml_engine)."),
        ("Digital Twin", "Mathematical model comparing actual system state against ideal healthy baseline.", "Without it, abnormal behavioral drift without threshold violation goes undetected.", "Live CPU, memory, latency, and request rate.", "Divergence score (0.0 to 1.0) indicating system physics violation.", "Controller, Dashboard.", "IMPLEMENTED (Rule/statistical divergence baseline in dashboard)."),
        ("Remediation Engine", "Self-healing subsystem that cleans memory, resets connections, and ramps down load.", "Without it, failed servers stay broken indefinitely until manual human restart.", "Failure signals, node health status, cooldown timers.", "REST commands to /simulate/recover, /stress/reset.", "Target server nodes, Failover Controller.", "FULLY IMPLEMENTED (remediation/remediation_engine.py)."),
        ("Streamlit Dashboard", "Unified mission control for visual telemetry, manual controls, and audit logs.", "Without it, operators have zero visual visibility into real-time health.", "Aggregated telemetry, proof logs, failover event history.", "Interactive web UI, downloadable audit PDF/CSV reports.", "Interacts with all system components.", "FULLY IMPLEMENTED (dashboard/app.py on port 8501).")
    ]

    for name, what, without, inp, out, comm, status in components:
        pdf.subsection_title(f"- {name} [{status}]")
        pdf.bullet_point("Role", what)
        pdf.bullet_point("Why Required", without)
        pdf.bullet_point("Input / Output", f"Receives {inp} ---> Produces {out}")
        pdf.bullet_point("Interfaces", comm)
        pdf.ln(1)

    # -------------------------------------------------------------
    # STAGE 3
    # -------------------------------------------------------------
    pdf.add_page()
    pdf.chapter_title(3, "The Complete End-to-End Request Flow")
    
    pdf.section_title("3.1 Tracing a Single HTTP Request (Normal vs. Predictive Failover)")
    pdf.body_text(
        "A critical distinction to emphasize in your interview is that USER TRAFFIC and MONITORING TRAFFIC "
        "flow through completely separated network paths. User requests NEVER pass through the ML model directly. "
        "The ML model evaluates telemetry asynchronously in the background. Here is the step-by-step trace:"
    )

    flow_steps = [
        ("Step 1: Request Origination", "A user clicks checkout or an external client executes an HTTP GET request directed at http://localhost:80."),
        ("Step 2: HAProxy Ingress", "The request arrives at the HAProxy container listening on port 80. HAProxy's frontend 'http_front' receives the TCP connection."),
        ("Step 3: Server Selection Logic", "HAProxy checks its backend pool 'servers_backend'. Server A is designated as active primary, while Server B and C are designated with the 'backup' flag. Since Server A is marked UP, HAProxy dispatches 100% of incoming client traffic to Server A on port 5001."),
        ("Step 4: Request Processing", "Server A's Flask WSGI application receives the HTTP GET request at '/', processes the payload, and increments its internal atomic request counter."),
        ("Step 5: Header Injection & Identification", "Server A constructs the HTTP response and explicitly adds the header 'X-Served-By: SERVER_A' along with a timestamp and JSON status. HAProxy relays this back to the user client."),
        ("Step 6: Asynchronous Telemetry Collection", "Completely decoupled from the user request, the Failover Controller executes an evaluation cycle every 1.2 seconds. It issues a GET request to http://server_a:5001/api/metrics, retrieving CPU utilization, RAM usage, active threads, and rolling average latency."),
        ("Step 7: Time-Series Window Buffer", "The controller appends the newest telemetry snapshot to an in-memory rolling FIFO buffer of length 10. This constructs the temporal sequence required for sequence modeling."),
        ("Step 8: ML Outage Risk Inference", "The normalized 10-step sequence is passed to the ML inference engine. The LSTM calculates the temporal slope across all features and returns an outage probability score (e.g., 0.875 or 87.5%)."),
        ("Step 9: Threshold Evaluation & Gatekeeping", "The Failover Controller compares the score against the configured threshold (0.80). Since 0.875 >= 0.80, it initiates a PREDICTIVE FAILOVER event. Notice: Server A is STILL RETURNING HTTP 200 at this exact instant!"),
        ("Step 10: Seamless HAProxy Traffic Redirection", "The controller executes a runtime routing directive against HAProxy, activating Server B as the designated target and freezing traffic to Server A. HAProxy immediately routes all subsequent incoming port 80 requests to Server B (port 5002)."),
        ("Step 11: Verification & Command Center Display", "The next user request returning through port 80 contains 'X-Served-By: SERVER_B'. Server A's request count freezes at 100, while Server B climbs. The Streamlit dashboard flashes an alert, logs the proof event, and displays the risk transition in real time.")
    ]

    for title, desc in flow_steps:
        pdf.bullet_point(title, desc)

    pdf.callout_box(
        "Critical Interview Clarification: Dual Traffic Separation",
        "Never tell the interviewer that user requests go through the ML model. The ML model takes 10-25ms to run; "
        "passing every request through it would introduce latency bottlenecks. The ML model is an ASYNCHRONOUS "
        "CONTROL PLANE process. User traffic is on the HIGH-SPEED DATA PLANE (HAProxy -> Server)."
    )

    # -------------------------------------------------------------
    # STAGE 4
    # -------------------------------------------------------------
    pdf.add_page()
    pdf.chapter_title(4, "The Monitoring & Telemetry Architecture")
    
    pdf.section_title("4.1 Core Telemetry Metrics Explained from Scratch")
    pdf.bullet_point("CPU Utilization (%)", "The percentage of time the virtual CPU spends executing user-space and kernel threads versus sitting idle. A sudden surge indicates computational lockups, regex denial-of-service, or unthrottled infinite loops.")
    pdf.bullet_point("Memory Utilization (MB / %)", "Physical RAM consumption. In Python servers, circular object references or unbounded global lists cause memory leaks. When RAM hits 100%, the OS kernel activates swap (crashing performance) or triggers the OOM killer.")
    pdf.bullet_point("Network Latency (ms)", "The elapsed round-trip time required to service an HTTP request. Latency is the single best early warning indicator because thread queuing and lock contention manifest as latency spikes long before a crash.")
    pdf.bullet_point("Disk Utilization (%)", "Storage capacity consumption. Unbounded logging or temporary scratch files filling disk space cause immediate crash failures in database writes and socket creation.")
    pdf.bullet_point("Error Rate (%)", "The proportion of requests resulting in HTTP 5xx server errors relative to total requests. In healthy operations, error rate is near 0.0%. A rising error rate reflects backend database or upstream dependency failures.")
    pdf.bullet_point("Health Check vs. Heartbeat", "A HEARTBEAT is a lightweight, periodic ping ('Are you alive?'). A HEALTH CHECK is an active query (e.g., GET /health) testing whether the application server can actually allocate memory and respond to HTTP traffic.")
    pdf.bullet_point("Metric Scraping vs. Time-Series Data", "TIME-SERIES data is a sequence of data points indexed in successive time order (Timestamp, Metric_1, Metric_2...). METRIC SCRAPING is the pull-based mechanism where a central monitor polls exporter endpoints periodically.")

    pdf.section_title("4.2 Sample Telemetry Progression Analysis")
    pdf.body_text("Consider the following 4-minute telemetry window leading up to a production failure:")

    # Table of metrics
    pdf.set_fill_color(30, 41, 59)
    pdf.set_text_color(255, 255, 255)
    pdf.set_font('Helvetica', 'B', 8)
    col_w = [25, 25, 25, 25, 80]
    headers = ["Timestamp", "CPU (%)", "Memory (%)", "Latency", "System State / Architectural Diagnostic"]
    for i, h in enumerate(headers):
        pdf.cell(col_w[i], 6, h, border=1, align='C', fill=True)
    pdf.ln()

    pdf.set_font('Helvetica', '', 7.5)
    pdf.set_text_color(30, 41, 59)
    sample_rows = [
        ("10:00", "45%", "50%", "40 ms", "Healthy baseline: Balanced load, zero queue backlog."),
        ("10:01", "58%", "62%", "55 ms", "Traffic ramp: Memory creeping up, latency nominal."),
        ("10:02", "72%", "75%", "95 ms", "Degradation onset: CPU contention, thread pool queuing begins."),
        ("10:03", "84%", "89%", "180 ms", "Critical risk: Memory saturation, latency 4.5x baseline. RISK >= 0.80.")
    ]
    for row in sample_rows:
        pdf.cell(col_w[0], 5.5, row[0], border=1, align='C')
        pdf.cell(col_w[1], 5.5, row[1], border=1, align='C')
        pdf.cell(col_w[2], 5.5, row[2], border=1, align='C')
        pdf.cell(col_w[3], 5.5, row[3], border=1, align='C')
        pdf.cell(col_w[4], 5.5, row[4], border=1)
        pdf.ln()
    pdf.ln(2)

    pdf.body_text(
        "Why a single metric is not enough: If you only evaluate CPU at 10:03 (84%), you might treat it as a temporary spike and do nothing. "
        "However, when analyzed as a TIME SERIES, you observe an accelerating positive slope across CPU, RAM, and Latency simultaneously. "
        "A 4.5x surge in latency combined with 89% RAM indicates imminent thread deadlock and memory starvation within 60 seconds."
    )

    # -------------------------------------------------------------
    # STAGE 5
    # -------------------------------------------------------------
    pdf.add_page()
    pdf.chapter_title(5, "The Machine Learning Pipeline & Outage Prediction")
    
    pdf.section_title("5.1 Machine Learning Fundamentals for Systems Engineering")
    pdf.bullet_point("Machine Learning", "Algorithms that learn underlying patterns from empirical historical data to make accurate probabilistic predictions on unseen future events without explicit hardcoded rules.")
    pdf.bullet_point("Supervised Learning", "Training a model using paired examples of inputs (server metrics) and known ground-truth labels (0 = Healthy, 1 = Outage within next 5 minutes).")
    pdf.bullet_point("Time-Series Classification", "Predicting whether a continuous temporal sequence of multidimensional telemetry vectors will culminate in a failure state.")
    pdf.bullet_point("LSTM (Long Short-Term Memory)", "A specialized Recurrent Neural Network (RNN) architecture engineered to capture long-term temporal dependencies without suffering from vanishing gradients.")

    pdf.callout_box(
        "Simple Intuitive Analogy: The Doctor vs. The Thermometer",
        "A simple threshold (e.g., CPU > 85%) is like a thermometer: if a patient's temperature hits 101F, it beeps. "
        "It doesn't know if the patient was running up stairs 2 minutes ago (harmless spike) or has an escalating infection.\n"
        "An LSTM is like an experienced ICU doctor: it observes the rate of change over the last 10 hours—heart rate rising, "
        "oxygen saturation slowly trending down, blood pressure dipping. It predicts a cardiac event BEFORE the patient collapses."
    )

    pdf.section_title("5.2 LSTM Architectural Deep Dive: Gates & Memory Cells")
    pdf.body_text(
        "Standard RNNs fail on long time-series because backpropagated gradients shrink exponentially (the vanishing gradient problem). "
        "An LSTM solves this using a specialized memory cell modulated by three non-linear gates:"
    )
    pdf.bullet_point("1. Forget Gate (f_t)", "Decides what historical information to discard from the cell state: f_t = sigma(W_f * [h_{t-1}, x_t] + b_f). If memory was temporarily high due to a completed batch job, the forget gate flushes it.")
    pdf.bullet_point("2. Input Gate (i_t)", "Decides which new telemetry signals to store in the cell state: i_t = sigma(W_i * [h_{t-1}, x_t] + b_i). Identifies accelerating slope in latency.")
    pdf.bullet_point("3. Cell State Update (C_t)", "The long-term memory conveyor belt: C_t = f_t * C_{t-1} + i_t * tanh(W_c * [h_{t-1}, x_t] + b_c). Carries persistent degradation patterns across time steps.")
    pdf.bullet_point("4. Output Gate (o_t)", "Filters the cell state to produce the hidden state representation: h_t = o_t * tanh(C_t). Passes to a Dense Sigmoid layer yielding the failure probability P(Outage) in [0.0, 1.0].")

    pdf.section_title("5.3 The Complete ML Pipeline")
    pipeline_str = (
        "Raw Metrics (/api/metrics) -> Data Preprocessing -> Robust MinMax Normalization ->\n"
        "Sliding Sequence Window (T=10 timesteps x 4 features) -> PyTorch LSTM Inference ->\n"
        "Sigmoid Activation -> Risk Probability (0.875) -> Decision Gate (>= 0.80) -> Trigger Failover"
    )
    pdf.code_block(pipeline_str)

    pdf.section_title("5.4 Critical Interview Questions on the Model")
    pdf.bullet_point("Why ML instead of a static CPU threshold (e.g., 85%)?", "A server can run safely at 95% CPU during high-throughput video encoding without crashing. Conversely, a server can crash at 40% CPU if a memory leak triggers OOM or threads deadlock. Static thresholds cause massive false alarms and miss non-CPU outages. ML evaluates multivariate correlation and trajectory.")
    pdf.bullet_point("Does an 80% risk score mean an 80% guarantee of crash?", "No. It is a calibrated probabilistic confidence score output by a sigmoid function. In high-availability engineering, 80% represents an optimal operating threshold: the cost of a false failover (brief TCP handoff to a healthy backup) is negligible, whereas the cost of a false negative (unmitigated downtime) is catastrophic.")
    pdf.bullet_point("How do we prevent data leakage?", "Time-series data cannot be split randomly using train_test_split! Doing so leaks future temporal patterns into past training windows. We strictly use chronological time-based splitting: training on days 1-14 and testing on days 15-20.")

    pdf.output(output_path)
    print(f"[SUCCESS] Generated Part 1 PDF: {output_path}")

if __name__ == "__main__":
    out = os.path.abspath(r"C:\Users\prath\OneDrive\Desktop\cloud-outage-prediction\Stage_1_to_5_Comprehensive_Mentor_Guide.pdf")
    build_pdf_part1(out)
