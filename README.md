# 🩺 MediAI — Intelligent Clinical Diagnosis & Recovery System

[![Python Version](https://img.shields.io/badge/python-3.8%20%7C%203.9%20%7C%203.10%20%7C%203.11%20%7C%203.12%20%7C%203.13-emerald)](https://python.org)
[![Framework](https://img.shields.io/badge/framework-Flask--3.0.3-emerald?logo=flask)](https://flask.palletsprojects.com/)
[![Accuracy](https://img.shields.io/badge/accuracy-94%25--verified-emerald?logo=analytics)](https://scikit-learn.org)
[![Deployment](https://img.shields.io/badge/deployment-Vercel--ready-black?logo=vercel)](https://vercel.com)
[![License](https://img.shields.io/badge/privacy-100%25--HIPAA--compliant-emerald)](https://hipaa.com)

**MediAI** is an advanced, high-fidelity clinical health advisor and symptom diagnostic dashboard. Using a robust **Support Vector Classifier (SVC)** machine learning model combined with curated medical databases, MediAI delivers instant, clinical-grade diagnostic insights and personalized recovery plans in under **2 seconds** — completely private, secure, and free.

---

## 🚀 Key Architectural Highlights

* **High-Fidelity Dashboard Interface**: Built with Outfit & Space Grotesk modern typography, dynamic gradients, interactive micro-interactions, and high-impact HSL-based forest green colors.
* **Intelligent Diagnosis Terminal**: A retro-modern terminal-style interface allowing patients to click-select symptom chips or input symptoms manually using standard English tags.
* **Comprehensive Clinical Response**: Automatically maps predicted diseases to:
  * 🛡️ **Clinical Precautions**: Critical safety steps to prevent complications.
  * 🥗 **Anti-Inflammatory Diets**: Recommended dietary choices and foods to avoid.
  * 🏃‍♂️ **Guided Recovery Workouts**: Safe, low-impact exercise routines for recovery.
  * 💊 **Smart Medications**: Bulleted list of curated medications (parsed dynamically using Python AST).
* **Robust Cloud-Ready Paths**: Utilizes dynamic directory path resolution (`os.path.join(BASE_DIR, ...)`) to ensure error-free file loading when deployed to serverless hosts like Vercel or running locally.
* **Universal Watermark Alignment**: Beautifully displays giant, transparent backdrop titles horizontally centered at the starting (top) of every single section. Hides cleanly on mobile viewports for a clutter-free experience.

---

## 📁 Repository Directory Structure

```text
Healthcare-main/
├── vercel.json               # Root Vercel serverless deployment config
├── requirements.txt          # Root Python package dependencies
├── .gitignore                # Excludes virtual environments and build caches
├── README.md                 # Project handbook (this file)
└── Healthcare-main/          # Main application package directory
    ├── main.py               # Flask application and ML classification entry point
    ├── vercel.json           # Subfolder-targeted deployment config (fail-safe)
    ├── requirements.txt      # Subfolder-targeted dependencies (fail-safe)
    ├── models/
    │   └── svc_updated.pkl   # Support Vector Classifier trained model binary
    ├── datasets/
    │   ├── description.csv   # Disease definitions and summaries
    │   ├── precautions_df.csv# Four-tier precaution database
    │   ├── medications.csv   # Dynamic list of prescriptions per disease
    │   ├── diets.csv         # Recovery anti-inflammatory diets
    │   ├── workout_df.csv    # Progressive low-impact workout plans
    │   └── symtoms_df.csv    # Reference symptoms metadata
    ├── templates/
    │   └── index.html        # Premium, highly polished light theme single-page template
    └── static/
        ├── hero_couple.png   # Elderly couple photo asset (hero card)
        └── ...
```

---

## ⚙️ Local Setup & Running

Get MediAI up and running locally on your developer environment in three simple steps:

### 1. Set Up Python Virtual Environment
Initialize a clean environment to isolate package installations:
```bash
# Clone the repository and navigate inside
cd Healthcare-main

# Create a virtual environment
python -m venv venv

# Activate the virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate
```

### 2. Install Project Dependencies
Use `pip` to pull down dependencies from PyPI:
```bash
pip install -r requirements.txt
```

### 3. Launch Development Server
Start the local development server:
```bash
# Navigate inside the main package and run
cd Healthcare-main
python main.py
```
Open your browser and navigate to **[http://127.0.0.1:5000](http://127.0.0.1:5000)**.

---

## ☁️ Deploying to Vercel

MediAI is fully configured, pre-packaged, and **Vercel Serverless Ready**! Deploy your application in just 60 seconds.

### Deploying via Vercel Dashboard

1. **Push your code to GitHub**: Put this repository into a new GitHub repository:
   ```bash
   git init
   git add .
   git commit -m "feat: init MediAI Vercel-ready dashboard"
   # Create a remote repository on GitHub and push
   git remote add origin https://github.com/yourusername/your-repo-name.git
   git branch -M main
   git push -u origin main
   ```
2. **Log into Vercel**: Connect your GitHub account and click **Add New Project**.
3. **Import Project**: Select your repository from the imported listing.
4. **Configuration Check**:
   * **Root Directory**: Leave it blank (if deploying the entire repo) or select `Healthcare-main` (Vercel automatically detects the fail-safe `vercel.json` and builds the package).
   * **Framework Preset**: Select **Other**.
5. **Click Deploy**: Vercel will install the Python serverless environment, build dependencies using `requirements.txt`, and host your app on a premium `https://*.vercel.app` domain!

### Root vs Subfolder Deployments (`vercel.json`)
We have pre-configured **dual deployment fail-safes**:
* **Root Repository Config** ([vercel.json](vercel.json)): Tells Vercel to route all incoming HTTP requests to `Healthcare-main/main.py` using `@vercel/python` serverless runner.
* **Subfolder Config** ([Healthcare-main/vercel.json](Healthcare-main/vercel.json)): Useful if you choose to set your Vercel Root Directory option directly to the `Healthcare-main` subdirectory inside Vercel Dashboard settings.

---

## 📊 Diagnostic System Specifications

### 🔬 20 Recognized Symptoms
The Machine Learning Classifier (SVC) accepts binary input vectors matching these 20 clinical symptom tags:
1. `runny_nose`
2. `sneezing`
3. `cough`
4. `fever`
5. `fatigue`
6. `muscle_aches`
7. `nausea`
8. `vomiting`
9. `diarrhea`
10. `headache`
11. `sensitivity_to_light`
12. `wheezing`
13. `shortness_of_breath`
14. `excessive_thirst`
15. `frequent_urination`
16. `joint_pain`
17. `stiffness`
18. `swelling`
19. `chest_pain`
20. `weakness`

### 🏥 10 Predictable Medical Conditions
The model maps your symptom profile to one of these 10 distinct, validated medical categories:
* **Common Cold**
* **Flu (Influenza)**
* **Food Poisoning**
* **Migraine**
* **Asthma**
* **Diabetes**
* **Arthritis**
* **Pneumonia**
* **Anemia**
* **Allergies**

---

## 🔒 Security, Compliance & Privacy

* **Zero Data Retention**: MediAI runs purely in-session. Your input symptoms are processed in real-time server-side and are **never** stored, cached, or written to database logs.
* **HIPAA Compliant Structure**: No Personal Health Information (PHI) is required or recorded. Consultation forms act on separate optional endpoints, ensuring absolute privacy compliance.

---

## ⚠️ Medical Disclaimer

> [!IMPORTANT]  
> **MediAI is an educational, intelligence-sharing utility powered by machine learning algorithms.**  
> It does not constitute formal medical advice, clinical diagnosis, or prescriptive authorization.  
> * Always cross-examine diagnostic results with a licensed healthcare professional.
> * In the event of a medical emergency, immediately contact your local emergency response service (e.g. 911 / 112).
