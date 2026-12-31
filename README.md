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

I'm a data person based in **Jakarta**. I build pipelines, dashboards and small AI systems that take boring, repetitive work off people's plates. Most of my time goes into **banking compliance**: regulators publish rules every day, and somebody has to find them, read them and act on them. I write the code that does the finding and the first pass of the reading. Outside work I build data engineering projects on public data, each one answering one business question.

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
   'RAG and AI agents', 'dashboards']             AS works_on,
  ['Python', 'SQL', 'dbt', 'Docker', 'Flask']     AS daily_tools,
  'Bahasa Indonesia · English'                    AS speaks
FROM `earth.indonesia`
WHERE coffee > 0 AND gym_days >= 3   -- usually both true
LIMIT 1;
```

### 🔭 Right now

- 🏦 **Compliance Digital Innovation @ CIMB Niaga.** I build the internal tools the Compliance team uses every day, from business requirements to deployment.
- 📄 **Smart Compliance Document** went live in production in December 2026. It's a Flask app on Windows Server and IIS with Active Directory login over LDAP, built and deployed by me. The Head of Compliance presented it to the President Director as a cost-efficiency initiative.
- 📡 **Regulation Radar**: crawlers I built for BI, OJK, LPS and ASPI that send new regulations, with the files, to business units every day.
- 🧰 **Data engineering portfolio**: nine projects on public and synthetic data, listed below.
- 🔎 Open to **Data Engineer, Data Analyst, AI Engineer and RPA** roles in any industry.

### ⭐ Featured project: IT Incident SLA Early Warning

> ServiceNow only marks a ticket as an SLA breach when the ticket is closed, a median of **16.7 days** after it was opened. By then nothing can be fixed.

I turned 141,712 real ServiceNow status changes (UCI) into one row per ticket, found where SLAs fail, and trained a risk score that runs the moment a ticket is opened. A React dashboard shows the service desk lead which new tickets to watch today and why.

- 🎯 **Flags 17.9% of tickets and catches 38.8% of the ones that later breach.** 47 of 100 flagged tickets breach SLA, against an average of 22. AUC 0.76 on months the model never saw.
- 🔁 **Every handoff costs SLA.** In May 2016, tickets that were never reassigned met SLA 90.1% of the time. Tickets reassigned five or more times met it 20.2% of the time.
- ⏳ **Breached tickets wait, they don't work.** They spent 146.8 hours on average waiting for user info, against 2.1 hours for tickets that met SLA.
- 🧪 **Every number is tested.** 19 dbt tests, 18 pytest tests including API contract tests, 10 frontend tests, and a Docker Compose smoke test in CI.

```mermaid
flowchart LR
  A["ServiceNow event log<br/>141,712 events"] --> B["dbt on DuckDB<br/>one row per ticket<br/>risk score + 19 tests"]
  B --> C["Parquet + manifest"]
  C --> D["Flask JSON API<br/>gunicorn"]
  D --> E["React dashboard<br/>nginx"]
```

`Python` · `DuckDB` · `dbt` · `Flask` · `React` · `TypeScript` · `Tailwind` · `Docker Compose` · `GitHub Actions`

### 🧱 Portfolio projects

Repos are being published one by one. If a project has no link yet, ask me for a walkthrough.


| Project | What it does | Stack |
|---|---|---|
| [**Fraud detection, real time**](https://github.com/Sultannn1/realtime-fraud-detection) | Scores card transactions as they stream in and blocks accounts mid-attack. Held back **82.5%** of fraud value with **0** legitimate customers blocked, p95 latency 129 ms through Kafka. | Kafka · Python · Postgres · Power BI |
| **IT incident SLA early warning** | Risk score at ticket open on real ServiceNow data, with a dashboard for the service desk lead. Catches 38.8% of future breaches by watching 17.9% of tickets. | DuckDB · dbt · Flask · React · Docker |
| **ECL and SLIK data quality** | Cleans credit data before the PSAK 109 provision is calculated and the SLIK report is filed. Found ECL understated by **5.0%** a month when stages are used as is. | DuckDB · dbt · Flask |
| **AP invoice agent** | AI agent that reads supplier invoices, runs a 3-way match against PO and goods receipt, and handles exceptions by email. **0 of 56** risky invoices reached payment approval. | Python · Postgres · LLM tools · Streamlit |
| **Tanya Regulasi** | RAG question answering over POJK, PBI and SEOJK documents. Every answer cites the document and page it came from. | React · Node.js · FastAPI · Docker |
| **Vulnerability risk and patch SLA** | Matches IT assets with NVD, CISA KEV and EPSS every day, scores each finding, and emails each unit its overdue patches. | Airflow · dbt · Postgres · Metabase |
| **User access review** | Matches HR data with accounts in three applications and runs five access rules. Caught **66 of 66** injected violations, 0 findings on clean data. | Python · Postgres · YAML rules · Excel |
| **Retail sales lakehouse** | Medallion pipeline on 100k Olist orders. Late orders are 6.8% of deliveries but **32.5%** of 1 and 2 star reviews. | PySpark · Delta · Databricks · Power BI |
| **BPS indicators on Azure** | Monthly province indicators from the BPS API into a star schema, with all infrastructure in one Bicep template. | Data Factory · ADLS Gen2 · Azure SQL · Bicep |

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
<img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white"/>
<img src="https://img.shields.io/badge/SQL-336791?style=for-the-badge&logo=postgresql&logoColor=white"/>
<img src="https://img.shields.io/badge/dbt-FF694B?style=for-the-badge&logo=dbt&logoColor=white"/>
<img src="https://img.shields.io/badge/DuckDB-FFF000?style=for-the-badge&logo=duckdb&logoColor=black"/>
<img src="https://img.shields.io/badge/Airflow-017CEE?style=for-the-badge&logo=apacheairflow&logoColor=white"/>
<img src="https://img.shields.io/badge/Kafka-231F20?style=for-the-badge&logo=apachekafka&logoColor=white"/>
<img src="https://img.shields.io/badge/Spark-E25A1C?style=for-the-badge&logo=apachespark&logoColor=white"/>
<img src="https://img.shields.io/badge/Databricks-FF3621?style=for-the-badge&logo=databricks&logoColor=white"/>
<img src="https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white"/>
<img src="https://img.shields.io/badge/Azure-0078D4?style=for-the-badge&logo=microsoftazure&logoColor=white"/>

**AI and apps**<br/>
<img src="https://img.shields.io/badge/RAG%20%26%20LLM%20agents-14374a?style=for-the-badge"/>
<img src="https://img.shields.io/badge/scikit--learn-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white"/>
<img src="https://img.shields.io/badge/Transformers-FFD21E?style=for-the-badge&logo=huggingface&logoColor=black"/>
<img src="https://img.shields.io/badge/Flask-000000?style=for-the-badge&logo=flask&logoColor=white"/>
<img src="https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white"/>
<img src="https://img.shields.io/badge/React-20232A?style=for-the-badge&logo=react&logoColor=61DAFB"/>
<img src="https://img.shields.io/badge/TypeScript-3178C6?style=for-the-badge&logo=typescript&logoColor=white"/>
<img src="https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white"/>

**BI and automation**<br/>
<img src="https://img.shields.io/badge/Power%20BI-F2C811?style=for-the-badge&logo=powerbi&logoColor=black"/>
<img src="https://img.shields.io/badge/Metabase-509EE3?style=for-the-badge&logo=metabase&logoColor=white"/>
<img src="https://img.shields.io/badge/Excel-217346?style=for-the-badge&logo=microsoftexcel&logoColor=white"/>
<img src="https://img.shields.io/badge/SharePoint%20API-0078D4?style=for-the-badge&logo=microsoftsharepoint&logoColor=white"/>
<img src="https://img.shields.io/badge/Figma-F24E1E?style=for-the-badge&logo=figma&logoColor=white"/>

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
