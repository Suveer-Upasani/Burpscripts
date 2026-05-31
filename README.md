# Autopentest: Automated Security Pipeline for Flask

Autopentest is a real-time security analysis tool designed for developers. It automates the cycle of testing Flask applications by triggering a full security scan every time you save your code. 

By integrating with **Burp Suite**, it ensures that every code change is immediately validated for common vulnerabilities like reflected input (XSS), missing security headers, and more.

## 🚀 The Workflow

The entire pipeline is orchestrated to run seamlessly in the background. Simply press `Ctrl+S` in your IDE, and Autopentest handles the rest:

```mermaid
graph TD
    A[Ctrl+S / File Save] --> B[File Watcher]
    B --> C[Restart Flask App]
    C --> D[Health Check]
    D --> E[Crawl Routes]
    E --> F[Generate Traffic via Burp]
    F --> G[Analyze Responses]
    G --> H[Generate HTML Report]
    H --> I[Open Report in Browser]
```

1.  **File Watcher**: Monitors your source directory for changes.
2.  **Restart Flask**: Automatically kills the old process and starts the fresh code.
3.  **Crawl Routes**: Discovers all reachable endpoints in your application.
4.  **Traffic Generation**: Routes all discovery traffic through Burp Suite (optional but recommended) for professional intercepting.
5.  **Analysis**: Tests for reflection markers, insecure cookies, and missing security headers (CSP, HSTS, etc.).
6.  **Reporting**: Aggregates findings into a clean, actionable HTML report.

---

## 📂 Project Structure

```text
autopentest/
├── watcher.py      # Pipeline Orchestrator & File Monitor
├── crawler.py      # Route Discovery & Traffic Generator
├── analyzer.py     # Security Heuristics & Analysis Engine
├── reporter.py     # HTML Report Generator
├── config.yaml     # Global Configuration
│
├── reports/        # Generated Security Reports
│   ├── latest.html
│   └── history/    # Archived scans
│
└── data/           # Internal state (routes, findings)
    ├── routes.json
    └── findings.json
```

---

## 🛠️ Installation

1.  **Clone the repository**:
    ```bash
    git clone <your-repo-url>
    cd burpscripts
    ```

2.  **Setup Virtual Environment**:
    ```bash
    python3 -m venv venv
    source venv/bin/activate
    pip install -r requirements.txt
    ```

3.  **Configure Burp Suite**:
    Ensure Burp is running on `http://127.0.0.1:8080` (or update `config.yaml` to match your settings).

---

## ⚙️ Configuration

The `config.yaml` file allows you to customize the behavior of the pipeline:

```yaml
watch:
  paths: ["../test_app"]
  patterns: ["*.py", "*.html"]

flask:
  run_command: ["../venv/bin/python", "app.py"]
  target_url: "http://127.0.0.1:5005"

proxy:
  enabled: true
  http: "http://127.0.0.1:8080"
```

---

## 🏃 Usage

To start the automated pipeline:

```bash
cd autopentest
python watcher.py
```

Now, every time you modify a file in your `test_app` directory, a new security scan will trigger automatically.

---

## 📊 Reports

After each scan, a report is generated and opened in your default browser. 

**Screenshot Placeholder: Dashboard View**
> ![Dashboard Sample](https://via.placeholder.com/800x400?text=Autopentest+Report+Dashboard)

**Screenshot Placeholder: Finding Details**
> ![Findings Sample](https://via.placeholder.com/800x400?text=Detailed+Vulnerability+Analysis)

---

## 🛡️ Security Disclaimer

This tool is for **educational and development purposes only**. The included `test_app` is intentionally vulnerable. Never run this tool against production environments or systems you do not have explicit permission to test.
