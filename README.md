# 🌱 Carbon Tracker SDK

A lightweight **Python SDK + dashboard** to estimate **cloud compute carbon emissions (CO₂e)** across **AWS, GCP, and Azure**.  
Perfect for **data scientists, MLOps engineers, and SREs** who want quick, auditable numbers for the footprint of their jobs.



## ✨ Features

- 🔎 **Simple, transparent model** (vCPU + RAM → kWh → kg CO₂e)  
- 📊 **Streamlit dashboard** for quick visual summaries  
- 🛠 **CLI & SDK** — estimate from CSV or programmatically  
- 🔗 Provider heuristics for **AWS / GCP / Azure** instance parsing  
- 📝 CSV **export & download** for reporting



## 📁 Project Structure

```
carbon-tracker-sdk/
├─ README.md
├─ pyproject.toml
├─ carbon_tracker/
│  ├─ __init__.py
│  ├─ estimator.py
│  ├─ utils.py
│  ├─ cli.py
│  ├─ cloud_providers/
│  │  ├─ __init__.py
│  │  ├─ aws.py
│  │  ├─ gcp.py
│  │  └─ azure.py
│  └─ dashboard/
│     └─ app.py
└─ examples/
   ├─ jobs_sample.csv
   └─ quick_start.ipynb (optional)
```



## 🚀 Quickstart

### 1. Install

```bash
git clone https://github.com/yourname/carbon-tracker-sdk.git
cd carbon-tracker-sdk
python -m venv .venv && source .venv/bin/activate
pip install pandas streamlit plotly click pyyaml
```

### 2. Estimate from CLI

```bash
python -m carbon_tracker.cli estimate --input examples/jobs_sample.csv --output results.csv
```

### 3. Launch Dashboard

```bash
streamlit run carbon_tracker/dashboard/app.py
```



## 🧩 Example CSV

```csv
provider,region,instance_type,vcpu,ram_gb,duration_seconds,utilization,timestamp
aws,us-east-1,m5.large,2,8,3600,0.7,2025-09-01T12:00:00Z
gcp,us-central1,n1-standard-1,1,3.75,7200,0.5,2025-09-02T15:00:00Z
azure,europe-west,Standard_D2s_v3,2,8,1800,1.0,2025-09-03T09:30:00Z
```


## ⚙️ How It Works

1. Estimate compute **power draw** from vCPU & RAM.  
2. Convert power × time → **energy (kWh)**.  
3. Apply **PUE (Power Usage Effectiveness)** for datacenter overhead.  
4. Multiply by **grid carbon intensity** → emissions in **kg CO₂e**.

> ⚠️ *This is a simplified model for transparency. Replace defaults (power draw, grid intensity, PUE) with measured values for accuracy.*



## 📈 Dashboard Preview

- Upload jobs CSV  
- View per-job, per-provider totals  
- Download emissions-enriched CSV  
- Interactive charts with **Plotly**



## 🔮 Next Steps

- Integrate **live grid intensity** (Electricity Maps API)  
- Add **GPU-specific models**  
- Provider APIs for real **instance specs**  
- GitHub Actions CI + tests

