<p align="center">
  <img src="assets/header.svg" alt="Masagus Sultan Syahri, Data Engineering, AI and Automation" width="100%"/>
</p>

<p align="center">
  <code>CIMB Niaga · Telkom University · Digital Skola</code>
</p>

<p align="center">
  <a href="https://www.linkedin.com/in/masagussultansyahri/"><img src="https://img.shields.io/badge/LinkedIn-Masagus%20Sultan%20Syahri-0A66C2?style=flat-square&logo=linkedin&logoColor=white" alt="LinkedIn"/></a>
  <a href="mailto:sultansahri868@gmail.com"><img src="https://img.shields.io/badge/Email-sultansahri868%40gmail.com-2a9d8f?style=flat-square&logo=gmail&logoColor=white" alt="Email"/></a>
  <img src="https://img.shields.io/badge/Based%20in-Jakarta-1f6f78?style=flat-square" alt="Based in Jakarta"/>
  <img src="https://img.shields.io/badge/Telkom%20University-Data%20Science%20'26-14374a?style=flat-square" alt="Telkom University Data Science 2026"/>
  <img src="https://komarev.com/ghpvc/?username=Sultannn1&style=flat-square&color=2a9d8f&label=profile%20views" alt="Profile views"/>
</p>

---

### 👋 Hey, I'm Sultan

I'm a data person based in **Jakarta**. I build pipelines, dashboards and small AI systems that take boring, repetitive work off people's plates. Most of my time goes into **banking compliance**: regulators publish rules every day, and somebody has to find them, read them and act on them. I write the code that does the finding and the first pass of the reading. Outside work I build data and AI projects on public or synthetic data, each one answering one business question.

```sql
-- whoami.sql
SELECT
  'Masagus Sultan Syahri'                         AS name,
  'Compliance Digital Innovation @ CIMB Niaga'    AS now,         -- internship track
  ['Compliance Data Analytics Intern @ CIMB Niaga',
   'Data Analyst Intern @ Telkom University FIF',
   'Junior UI/UX Designer @ Mayar Indonesia']     AS before,
  'B.Sc. Data Science, Telkom University (2026)'  AS alma_mater,
  'Jakarta'                                       AS based_in,
  ['data pipelines', 'compliance automation',
   'machine learning', 'cloud pipelines',
   'RAG and AI agents', 'dashboards']             AS works_on,
  ['Python', 'SQL', 'dbt', 'Docker', 'Flask']     AS daily_tools,
  'Bahasa Indonesia · English'                    AS speaks
FROM `earth.indonesia`
WHERE coffee > 0 AND gym_days >= 3   -- usually both true
LIMIT 1;
```

### 🔭 Right now

- 🏦 **Compliance Digital Innovation @ CIMB Niaga.** I build the internal tools the Compliance team uses every day, from business requirements to deployment.
- 📄 **Smart Compliance Document** went live in production in December 2026. I built and deployed it myself: a Flask app on Windows Server and IIS, with Active Directory login over LDAP. The Head of Compliance presented it to the President Director as a cost-efficiency initiative.
- 📡 **Regulation Radar**: crawlers I built for BI, OJK, LPS and ASPI that send new regulations, with the files, to business units every day.
- 🧰 **Portfolio**: projects in data engineering, data science, cloud, LLM systems and security, grouped by field below.
- 🔎 Open to **Data Engineer, Data Analyst, AI Engineer and RPA** roles in any industry.

### ⭐ Featured project: IT Incident SLA Early Warning

> ServiceNow only marks a ticket as an SLA breach when the ticket is closed, a median of **16.7 days** after it was opened. By then nothing can be fixed.

I turned 141,712 real ServiceNow status changes (UCI) into one row per ticket, found where SLAs fail, and trained a risk score that runs the moment a ticket is opened. A React dashboard shows the service desk lead which new tickets to watch today and why.

- 🎯 **Flags 17.9% of tickets and catches 38.8% of the ones that later breach.** 47 of 100 flagged tickets breach SLA, against an average of 22. AUC 0.76 on months the model never saw.
- 🔁 **Every handoff costs SLA.** In May 2016, tickets that were never reassigned met SLA 90.1% of the time. Tickets reassigned five or more times met it 20.2% of the time.
- ⏳ **Breached tickets mostly sit and wait.** They spent 146.8 hours on average waiting for user info. Tickets that met SLA spent 2.1 hours.
- 🧪 **Every number is tested.** 19 dbt tests, 18 pytest tests including API contract tests, 10 frontend tests, and a Docker Compose smoke test in CI.

```mermaid
flowchart LR
  A["ServiceNow event log<br/>141,712 events"] --> B["dbt on DuckDB<br/>one row per ticket<br/>risk score + 19 tests"]
  B --> C["Parquet + manifest"]
  C --> D["Flask JSON API<br/>gunicorn"]
  D --> E["React dashboard<br/>nginx"]
```

`Python` · `DuckDB` · `dbt` · `Flask` · `React` · `TypeScript` · `Tailwind` · `Docker Compose` · `GitHub Actions`

### 🧱 Projects by field

| Field | What I work on | Start with |
|---|---|---|
| [**Data engineering**](#data-engineering) | Streaming, batch pipelines, data quality, access and risk data | Real-time fraud detection |
| [**Data science**](#data-science) | Risk scoring, NLP, classification, forecasting, reinforcement learning | IT incident SLA early warning |
| [**Cloud**](#cloud) | Azure, Databricks, Google Cloud, infrastructure as code | BPS indicators on Azure |
| [**LLM and AI agents**](#llm-and-ai-agents) | Multi-agent systems, RAG, tool calling, human approval | Data Engineer Agents |
| [**AI infrastructure**](#ai-infrastructure) | Retrieval, evaluation in CI, model switching, guardrails, MCP | Tanya Regulasi |
| [**Security and systems**](#security-and-systems) | Data masking, security posture scanning, Rust, WebAssembly | Tirai |

Repos are being published one by one. If a project has no link yet, ask me for a walkthrough.

#### Data engineering

| Project | What it does | Stack |
|---|---|---|
| [**Fraud detection, real time**](https://github.com/Sultannn1/realtime-fraud-detection) | Scores card transactions as they stream in and blocks accounts mid-attack. Held back **82.5%** of fraud value with **0** legitimate customers blocked, p95 latency 129 ms through Kafka. | Kafka · Python · Postgres · Power BI |
| **ECL and SLIK data quality** | Cleans credit data before the PSAK 109 provision is calculated and the SLIK report is filed. Found ECL understated by **5.0%** a month when stages are used as is. | DuckDB · dbt · Flask |
| **Vulnerability risk and patch SLA** | Matches IT assets with NVD, CISA KEV and EPSS every day, scores each finding, and emails each unit its overdue patches. | Airflow · dbt · Postgres · Metabase |
| **User access review** | Matches HR data with accounts in three applications and runs five access rules. Caught **66 of 66** injected violations, 0 findings on clean data. | Python · Postgres · YAML rules · Excel |

#### Data science

| Project | What it does | Stack |
|---|---|---|
| **IT incident SLA early warning** | Risk score at ticket open on real ServiceNow data. Catches **38.8%** of future breaches by watching 17.9% of tickets, AUC 0.76 on unseen months. | SQL · dbt · DuckDB · React |
| **Language anxiety detection** (thesis) | ALBERT-GRU ensemble on EFL essays, evaluated with 5×10 repeated stratified k-fold. Macro-F1 0.582. | ALBERT · GRU |
| [**Stress detection from social media**](https://github.com/Sultannn1/CapstoneProject-StressDetection) | Fine-tunes BERT to separate stressed from non-stressed Reddit and Twitter posts. | PyTorch · Transformers · NLTK |
| [**Dynamic pricing**](https://github.com/Sultannn1/DynamicPricing-ReinforcementLearningAndClustering) | Groups products with hierarchical clustering, then trains an actor-critic agent to set prices. | PyTorch · SciPy |
| [**Customer churn**](https://github.com/Sultannn1/CustomerChurn-AdaBoost) | AdaBoost churn classifier tuned with cross-validation, 81% test accuracy. | scikit-learn |
| [**Customer segmentation**](https://github.com/Sultannn1/CustomerSegmentation-RandomForest) | K-means segments on age, gender and income, with a random forest that assigns new customers to them. | scikit-learn |
| [**Campaign efficiency**](https://github.com/Sultannn1/KlasifikasiEfisiensiKampanye-LogisticRegressionAndRandomForest.) | Classifies marketing campaigns by return on investment and shows which features matter most. | scikit-learn |
| [**Credit default risk**](https://github.com/Sultannn1/HCI-Intern-Based-Project) | Home Credit virtual internship: default classification with class imbalance handling. | PyCaret · imbalanced-learn |
| **Seattle weather forecasting** ([1](https://github.com/Sultannn1/AnalisisDeretWaktu), [2](https://github.com/Sultannn1/AnalisisDeretWaktu2)) | ARIMA modelling on daily weather from 1948 to 2017, from stationarity tests to residual checks. | statsmodels |

#### Cloud

| Project | What it does | Platform |
|---|---|---|
| **BPS indicators on Azure** | Monthly province indicators from the BPS API into a star schema, with all infrastructure in one Bicep template and a monthly budget alert. | Data Factory · ADLS Gen2 · Azure SQL · Bicep |
| **Retail sales lakehouse** | Medallion pipeline on 100k Olist orders. Late orders are 6.8% of deliveries but **32.5%** of 1 and 2 star reviews. | Databricks · Delta · PySpark · Power BI |
| **Cloud Run delivery for Tanya Regulasi** | GitHub Actions workflow that tests, evaluates retrieval, builds three images and deploys them. | Google Cloud Run · Artifact Registry |

#### LLM and AI agents

| Project | What it does | Stack |
|---|---|---|
| **Data Engineer Agents** | Five agents turn a messy CSV into a tested dbt model, repair failing tests, then wait for a person to approve publishing. Matched the answer key on two synthetic datasets with different schemas. | FastAPI · DuckDB · dbt · React · MCP |
| **AP invoice agent** | Reads supplier invoices, runs a 3-way match against PO and goods receipt, and handles exceptions by email. **0 of 56** risky invoices reached payment approval. | Python · Postgres · LLM tools · Streamlit |
| **Tanya Regulasi** | RAG question answering over POJK, PBI and SEOJK documents. Every answer cites the document and page it came from. | React · Node.js · FastAPI · Docker |
| **Dasbor Chat** | Upload a CSV, get a dashboard, then change the charts by chatting in Indonesian. The LLM picks from 8 tools and code does the math. | React · FastAPI · DuckDB |

#### AI infrastructure

An LLM needs plumbing around it before anyone can trust the output. These are the parts I've built.

| Building block | How I built it | Used in |
|---|---|---|
| **Hybrid retrieval** | FAISS and BM25 merged with Reciprocal Rank Fusion, plus optional cross-encoder reranking | Tanya Regulasi |
| **Evaluation in CI** | The build fails when retrieval hit@k drops below the threshold | Tanya Regulasi |
| **Model switching** | Groq, Gemini or a local Ollama model chosen by environment variable, with a rule-based fallback | Dasbor Chat |
| **Gateway** | JWT login, rate limiting and an internal token in front of the AI service | Tanya Regulasi |
| **Guardrails** | The model fills a typed plan and never writes raw SQL. Prompt injection in the data is flagged, and personal data blocks publishing. | Data Engineer Agents |
| **MCP server** | Other agents can run the pipeline as a tool, without the right to approve it | Data Engineer Agents |

#### Security and systems

| Project | What it does | Stack |
|---|---|---|
| **Tirai** | Masks Indonesian personal data in CSV files, logs and text, in the browser or on the command line. On its first run over 60 handwritten chat messages it covered **77.6%** of personal data, against 63.3% for common regex patterns. | Rust · Blood · WebAssembly · React |
| **Benteng** | Read-only security posture scanner for sites you own: TLS, headers, cookies, CORS, exposed files and known CVEs, each with a fix. | Rust · axum · React |

### 🛠️ At work

| Project | What it does | Stack |
|---|---|---|
| **Smart Compliance Document** · *CIMB Niaga* | Compliance document automation used from the browser. Live in production since December 2026. I did everything from requirements to deployment, including Active Directory login. | Flask · IIS · SQL Server · AD/LDAP |
| **Regulation Radar** · *CIMB Niaga* | Daily crawlers for BI, OJK, LPS and ASPI, down to press releases. New regulations reach business units the same day. | Python · web scraping · Power BI API |
| **FRAML Insight PoC** · *CIMB Niaga* | Finds mule-account networks with community detection and PageRank, then drafts the compliance filings with RAG. Synthetic data only. | Graph analytics · RAG · Flask |
| **Regulation upload automation** · *CIMB Niaga* | Moves regulation files and metadata into the new SharePoint e-Manual without clicking through thousands of documents. | Python · SharePoint REST API |
| **Bank-wide GenAI, compliance module** · *CIMB Niaga* | Migrated internal and external regulations since 1999 as the module's data source, and wrote its resilience UAT for prompt injection and restricted requests. | SharePoint · UAT |
| **Faculty dashboard** · *Telkom University FIF* | Data analyst internship: dashboard fed from Google Sheets through the Google Cloud API. | Google Sheets API · GCP |

Most of this lives in private company repos, so ask me about it anytime.

### 🎓 Thesis

> 📜 **Optimizing an ALBERT-GRU ensemble with k-fold cross-validation to detect language anxiety**<br/>
> NLP on EFL essays, evaluated with 5×10 repeated stratified k-fold. Accuracy 67.84%, macro-F1 0.582.

### 🧭 Journey

| When | Where | Role |
|---|---|---|
| Sep 2026 to now | 🏦 CIMB Niaga | Compliance Digital Innovation (internship track) |
| Apr 2026 to Sep 2026 | 🏦 CIMB Niaga | Compliance Data Analytics Intern |
| Jun 2025 to Oct 2025 | 🎓 Telkom University, Faculty of Informatics | Data Analyst Intern |
| | 🏠 Home Credit × Rakamin | Virtual Internship |
| | 🎨 Mayar Indonesia | Junior UI/UX Designer (Digital Skola internship) |
| 2023 | 📚 Digital Skola | Data Analytics, and UI/UX Design bootcamps |
| 2022 to 2026 | 🎓 Telkom University | B.Sc. Data Science |

### 🤝 Organizations

| When | Where | Role |
|---|---|---|
| 2025 to 2026 | HIMADS Telkom University | **Chairman of BPM** (oversight board), coordinating 85+ members |
| 2024 to 2025 | HIMADS Telkom University | Vice Chairperson of the National Infographics Competition, Human Resources staff, and coordinator roles for the Study Group, Student Resource Development and Company Visit |

### 🧰 Toolbox

**Data engineering**<br/>
<img alt="Python" src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white"/>
<img alt="SQL" src="https://img.shields.io/badge/SQL-336791?style=for-the-badge&logo=postgresql&logoColor=white"/>
<img alt="dbt" src="https://img.shields.io/badge/dbt-FF694B?style=for-the-badge&logo=dbt&logoColor=white"/>
<img alt="DuckDB" src="https://img.shields.io/badge/DuckDB-FFF000?style=for-the-badge&logo=duckdb&logoColor=black"/>
<img alt="Airflow" src="https://img.shields.io/badge/Airflow-017CEE?style=for-the-badge&logo=apacheairflow&logoColor=white"/>
<img alt="Kafka" src="https://img.shields.io/badge/Kafka-231F20?style=for-the-badge&logo=apachekafka&logoColor=white"/>
<img alt="Spark" src="https://img.shields.io/badge/Spark-E25A1C?style=for-the-badge&logo=apachespark&logoColor=white"/>

**Data science**<br/>
<img alt="scikit-learn" src="https://img.shields.io/badge/scikit--learn-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white"/>
<img alt="PyTorch" src="https://img.shields.io/badge/PyTorch-EE4C2C?style=for-the-badge&logo=pytorch&logoColor=white"/>
<img alt="Transformers" src="https://img.shields.io/badge/Transformers-FFD21E?style=for-the-badge&logo=huggingface&logoColor=black"/>
<img alt="pandas" src="https://img.shields.io/badge/pandas-150458?style=for-the-badge&logo=pandas&logoColor=white"/>
<img alt="statsmodels" src="https://img.shields.io/badge/statsmodels-14374a?style=for-the-badge"/>

**Cloud and delivery**<br/>
<img alt="Azure" src="https://img.shields.io/badge/Azure-0078D4?style=for-the-badge"/>
<img alt="Databricks" src="https://img.shields.io/badge/Databricks-FF3621?style=for-the-badge&logo=databricks&logoColor=white"/>
<img alt="Google Cloud" src="https://img.shields.io/badge/Google%20Cloud-4285F4?style=for-the-badge&logo=googlecloud&logoColor=white"/>
<img alt="Docker" src="https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white"/>
<img alt="GitHub Actions" src="https://img.shields.io/badge/GitHub%20Actions-2088FF?style=for-the-badge&logo=githubactions&logoColor=white"/>

**LLM and AI infrastructure**<br/>
<img alt="RAG" src="https://img.shields.io/badge/RAG-14374a?style=for-the-badge"/>
<img alt="LLM agents" src="https://img.shields.io/badge/LLM%20agents-14374a?style=for-the-badge"/>
<img alt="MCP" src="https://img.shields.io/badge/MCP-14374a?style=for-the-badge"/>
<img alt="FAISS" src="https://img.shields.io/badge/FAISS-0467DF?style=for-the-badge"/>
<img alt="Ollama" src="https://img.shields.io/badge/Ollama-000000?style=for-the-badge&logo=ollama&logoColor=white"/>
<img alt="FastAPI" src="https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white"/>

**Apps and systems**<br/>
<img alt="React" src="https://img.shields.io/badge/React-20232A?style=for-the-badge&logo=react&logoColor=61DAFB"/>
<img alt="TypeScript" src="https://img.shields.io/badge/TypeScript-3178C6?style=for-the-badge&logo=typescript&logoColor=white"/>
<img alt="Node.js" src="https://img.shields.io/badge/Node.js-5FA04E?style=for-the-badge&logo=nodedotjs&logoColor=white"/>
<img alt="Flask" src="https://img.shields.io/badge/Flask-000000?style=for-the-badge&logo=flask&logoColor=white"/>
<img alt="Streamlit" src="https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white"/>
<img alt="Rust" src="https://img.shields.io/badge/Rust-000000?style=for-the-badge&logo=rust&logoColor=white"/>
<img alt="WebAssembly" src="https://img.shields.io/badge/WebAssembly-654FF0?style=for-the-badge&logo=webassembly&logoColor=white"/>

**BI and automation**<br/>
<img alt="Power BI" src="https://img.shields.io/badge/Power%20BI-F2C811?style=for-the-badge"/>
<img alt="Metabase" src="https://img.shields.io/badge/Metabase-509EE3?style=for-the-badge&logo=metabase&logoColor=white"/>
<img alt="Excel" src="https://img.shields.io/badge/Excel-217346?style=for-the-badge"/>
<img alt="SharePoint API" src="https://img.shields.io/badge/SharePoint%20API-0078D4?style=for-the-badge"/>
<img alt="Figma" src="https://img.shields.io/badge/Figma-F24E1E?style=for-the-badge&logo=figma&logoColor=white"/>

### 📈 On GitHub

<p align="center">
  <img src="assets/stats.svg" alt="Commits in the last 12 months, public repos, and most used languages" width="500"/>
</p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Sultannn1/Sultannn1/output/snake.svg"/>
    <img src="https://raw.githubusercontent.com/Sultannn1/Sultannn1/output/snake.svg" alt="Contribution graph eaten by a snake"/>
  </picture>
</p>

<p align="center"><i>Always happy to talk about pipelines, compliance automation, or the next thing worth automating.</i></p>

<p align="center">
  <img src="assets/footer.svg" alt="" width="100%"/>
</p>
