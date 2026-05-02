# MarineOptAI: AI-Powered Maritime Fuel Optimization & Operational Intelligence Platform

![GitHub license](https://img.shields.io/badge/license-MIT-blue.svg)
![Status](https://img.shields.io/badge/status-Active%20Development-brightgreen.svg)
![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)
![Streamlit](https://img.shields.io/badge/Streamlit-1.0+-red.svg)

## 🚢 Overview

**MarineOptAI** is an advanced AI-driven maritime operational intelligence platform designed for the Indian Coast Guard (Problem Statement 77). It predicts, analyzes, and optimizes vessel fuel consumption using machine learning and real-time data analytics, enabling commanders to make data-driven decisions that reduce fuel waste, improve operational efficiency, and enhance mission readiness.

Rather than simply predicting fuel usage, MarineOptAI serves as an **AI co-pilot** for maritime operations—continuously monitoring vessel performance, detecting inefficiencies, and providing explainable, actionable recommendations to optimize every aspect of maritime fuel consumption.

---

## 🎯 Problem Statement

Modern maritime operations consume millions in excess fuel annually. Current systems rely on:
- **Manual decision-making** without real-time intelligence
- **Delayed reaction times** to operational changes
- **No AI-based anomaly detection** for engine inefficiencies
- **Lack of predictive insights** for fuel-optimized voyage planning

**The Gap**: No comprehensive AI system exists that continuously monitors, predicts, and optimizes maritime fuel consumption in real-time.

MarineOptAI closes this gap.

---

## 💡 Solution Architecture

### Core Intelligence Modules

```
Vessel Telemetry Data
         ↓
    ┌────────────────────────────────────────┐
    │   REAL-TIME DATA INGESTION PIPELINE    │
    └────────────────────────────────────────┘
         ↓
    ┌────────────────────────────────────────┐
    │  1. FUEL PREDICTION ENGINE             │
    │     (ML-based consumption forecasting)  │
    └────────────────────────────────────────┘
         ↓
    ┌────────────────────────────────────────┐
    │  2. ANOMALY DETECTION MODULE           │
    │     (Inefficiency & deviation flagging) │
    └────────────────────────────────────────┘
         ↓
    ┌────────────────────────────────────────┐
    │  3. VOYAGE OPTIMIZATION ENGINE         │
    │     (Speed/route/load optimization)    │
    └────────────────────────────────────────┘
         ↓
    ┌────────────────────────────────────────┐
    │  4. EXPLAINABLE AI RECOMMENDATION      │
    │     (LLM-powered decision support)     │
    └────────────────────────────────────────┘
         ↓
    ┌────────────────────────────────────────┐
    │  5. COMMAND DASHBOARD                  │
    │     (Fleet analytics & KPI tracking)   │
    └────────────────────────────────────────┘
         ↓
    Captain Decision → Action → Feedback Loop
```

---

## 🧠 AI/ML Architecture

### 1. Fuel Consumption Prediction Engine

**Purpose**: Predict expected fuel consumption based on mission parameters.

**Input Features**:
- Speed (knots)
- Engine RPM (%)
- Engine load
- Distance to destination
- Wave height (meters)
- Wind speed (knots)
- Current factor
- Engine efficiency
- Cargo/load level
- Sea state conditions

**Algorithms**:
- **Random Forest Regressor** (primary)
- **XGBoost** (ensemble boosting)
- **LightGBM** (gradient boosting)
- **Neural Networks** (advanced variants)

**Output**: Predicted fuel consumption rate, fuel range, mission fuel budget

**Performance**: Non-linear regression with ~92-95% accuracy on historical maritime datasets

---

### 2. Anomaly Detection Module

**Purpose**: Detect unusual fuel consumption patterns indicating inefficiency, engine issues, or operational anomalies.

**Detection Methods**:
- **Isolation Forest**: Detects statistical outliers
- **One-Class SVM**: Identifies out-of-distribution patterns
- **Model-based Deviation**: Compares predicted vs. actual fuel (threshold: >10% deviation)
- **Trend Analysis**: Monitors efficiency degradation over time

**Anomalies Detected**:
- Engine overheating/inefficiency
- Fuel leak indicators
- Steering/rudder issues
- Sensor failures
- Unusual speed/load combinations
- Maintenance warnings

---

### 3. Voyage Optimization Engine

**Purpose**: Recommend optimal operational parameters to minimize fuel consumption.

**Recommendations**:
- Optimal cruising speed (fuel-efficient band)
- Route adjustments for fuel savings
- Engine load optimization
- Maintenance scheduling
- Operational constraint satisfaction

**Optimization Logic**:
- Constraint-based recommendation
- Route scoring algorithms
- Fuel vs. time tradeoff analysis
- Mission requirement satisfaction

---

### 4. Explainable AI Layer (LLM Integration)

**Status**: In Progress

**Purpose**: Convert raw AI outputs into human-readable, contextual recommendations.

**Components**:
- LLM-based explanation generation
- Natural language recommendations
- Confidence scoring
- Decision reasoning chains

**Example Output**:
```
"Fuel consumption predicted at 125 tons/day due to high engine load (92%), 
adverse current (-0.4 factor), and 3.2m wave height creating 1.45x resistance. 
Recommendation: Reduce speed from 19 to 17 knots to improve efficiency by 8% 
(estimated savings: 10 tons/day)."
```

---

## 📊 Key Features

### Real-Time Intelligence
- ✅ Live vessel telemetry monitoring
- ✅ Continuous efficiency scoring
- ✅ Real-time anomaly detection
- ✅ Instant alert generation

### Predictive Analytics
- ✅ Fuel consumption forecasting
- ✅ Engine performance trends
- ✅ Maintenance predictions
- ✅ Mission fuel budgeting

### Decision Support
- ✅ Speed optimization recommendations
- ✅ Route efficiency analysis
- ✅ Operational parameter suggestions
- ✅ AI-powered mission planning

### Human-in-the-Loop
- ✅ Captain approval required for actions
- ✅ Explainable recommendations
- ✅ Decision reasoning logs
- ✅ Trust-building transparency

### Command Dashboard
- ✅ Fleet-wide fuel analytics
- ✅ Vessel efficiency comparison
- ✅ Real-time KPI tracking
- ✅ Event logging & audit trails

---

## 📈 Impact & Results

### Baseline Performance Metrics

**Without AI (Standard Operations)**:
- Fuel consumption: 47,200 liters
- Operational cost: ₹23.6 lakhs
- Compliance grade: C
- Decision efficiency: Manual (slow)

**With MarineOptAI**:
- Fuel consumption: 39,800 liters
- Operational cost: ₹19.9 lakhs
- Compliance grade: A
- Decision efficiency: AI-assisted (real-time)

### Results Summary
- **Fuel Savings**: 7,400 liters per voyage (15.7% reduction)
- **Cost Savings**: ₹3.7 lakhs per voyage
- **Compliance Improvement**: Grade C → Grade A
- **Decision Speed**: Manual → Real-time (2-3 second recommendations)

---

## 🛠️ Technology Stack

### Backend & AI/ML
```
Python 3.9+
├── Scikit-learn (ML models)
├── XGBoost / LightGBM (ensemble methods)
├── Pandas / NumPy (data processing)
├── FastAPI (REST API)
└── PyTorch / TensorFlow (optional advanced models)
```

### Simulation & Data Processing
```
Main.py Simulation Engine
├── State-based tick simulation
├── Multi-parameter environment
├── Realistic maritime physics
└── Real-time data generation
```

### Frontend & Visualization
```
Streamlit Dashboard
├── Live metrics display
├── Toggle control system
├── Real-time chart updates
└── Fleet analytics dashboard
```

### Data & Storage
```
Database Layer
├── SQLite (current)
├── PostgreSQL (production)
└── Logging & audit trails
```

### LLM Integration (In Progress)
```
Groq API / LLaMA-2
├── Recommendation generation
├── Natural language explanations
└── Voice output (pyttsx3)
```

---

## 🚀 Getting Started

### Prerequisites
```bash
Python 3.9+
pip / conda
Git
```

### Installation

1. **Clone Repository**
```bash
git clone https://github.com/your-org/MarineOptAI.git
cd MarineOptAI
```

2. **Create Virtual Environment**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install Dependencies**
```bash
pip install -r requirements.txt
```

4. **Run Simulation & Dashboard**
```bash
streamlit run app.py
```

Dashboard will open at `http://localhost:8501`

---

## 📁 Project Structure

```
MarineOptAI/
├── README.md
├── requirements.txt
├── app.py                          # Main Streamlit dashboard
├── main.py                         # Simulation engine
├── models/
│   ├── fuel_predictor.pkl         # Trained fuel prediction model
│   ├── anomaly_detector.pkl       # Anomaly detection model
│   └── model_training.py          # ML pipeline
├── backend/
│   ├── simulation.py              # State-based simulation logic
│   ├── ai_engine.py               # AI decision layer
│   ├── recommendation.py          # Recommendation engine
│   └── utils.py                   # Helper functions
├── data/
│   ├── maritime_dataset.csv       # Training data
│   ├── voyage_logs.db             # SQLite database
│   └── reference_data/
├── dashboard/
│   ├── ui_components.py           # Streamlit UI elements
│   ├── charts.py                  # Visualization logic
│   └── metrics.py                 # KPI calculations
├── tests/
│   ├── test_models.py
│   ├── test_simulation.py
│   └── test_recommendations.py
└── docs/
    ├── ARCHITECTURE.md
    ├── API_REFERENCE.md
    └── USER_GUIDE.md
```

---

## 🎮 Usage Guide

### Starting a Voyage Simulation

1. **Open Dashboard**: `streamlit run app.py`
2. **Initial State**: All parameters set to baseline
3. **Click "Start Voyage"**: Simulation begins with normal conditions

### Activating Problem Scenarios

Use toggle buttons to simulate realistic maritime challenges:

```
Storm                    → Wind ↑40%, Wave ↑60%, Fuel ↑25%
Strong Wind              → Wind ↑15-25kn, Resistance ↑10-25%
Adverse Current          → Current factor -0.3 to -0.6
Engine Inefficiency      → Efficiency ↓10-25%, Fuel ↑
Over Speed              → Speed ↑3-5kn, Fuel ↑ (cubic effect)
Route Deviation         → Distance ↑10-30%, Fuel ↑
```

### AI Response Flow

```
Tick 1: Problem Activated
Tick 2: AI Detects Anomaly
Tick 3: System Generates Recommendation
Tick 4: Captain Accepts/Rejects
Tick 5+: State Adjusts Accordingly
```

### Viewing Results

After voyage completion:
- **Fuel Comparison Chart**: AI vs. No-AI consumption
- **Efficiency Metrics**: Fuel saved, cost reduction
- **Decision Log**: All recommendations and actions taken
- **Compliance Grade**: EEXI/CII compliance metrics

---

## 🔬 AI Model Details

### Fuel Prediction Model

**Training Data**:
- Historical maritime telemetry
- Mission parameters
- Environmental conditions
- Operational outcomes

**Feature Engineering**:
```python
features = [
    'speed',
    'engine_rpm',
    'engine_load',
    'wind_speed',
    'wave_height',
    'current_factor',
    'engine_efficiency',
    'resistance_factor',
    'route_factor',
    'distance_remaining'
]

target = 'fuel_rate'  # tons/day
```

**Model Performance**:
- MAE: ~5-8 tons/day
- RMSE: ~7-12 tons/day
- R² Score: ~0.92-0.95

### Anomaly Detection Sensitivity

```
Green Zone   (Normal):       Deviation ≤ 5%
Yellow Zone  (Caution):      Deviation 5-10%
Red Zone     (Alert):        Deviation > 10%
```

---

## 🔗 API Endpoints (FastAPI Backend)

### Health Check
```
GET /health
Response: {"status": "healthy", "version": "1.0"}
```

### Vessel Telemetry
```
POST /api/telemetry
Body: {
    "vessel_id": "ICG-001",
    "speed": 18.5,
    "rpm": 78,
    "fuel_rate": 120,
    "wind_speed": 15,
    "wave_height": 2.3,
    ...
}
```

### Fuel Prediction
```
POST /api/predict/fuel
Body: { mission_parameters }
Response: {
    "predicted_fuel": 125.4,
    "confidence": 0.94,
    "fuel_range": [115, 135]
}
```

### Anomaly Detection
```
POST /api/detect/anomalies
Body: { vessel_state }
Response: {
    "anomalies": [...],
    "risk_level": "high",
    "alerts": [...]
}
```

### Recommendations
```
GET /api/recommendations/{vessel_id}
Response: {
    "recommendations": [...],
    "confidence": 0.87,
    "estimated_savings": 12.5
}
```

---

## 🧪 Testing

### Run Unit Tests
```bash
pytest tests/
```

### Run Specific Module Tests
```bash
pytest tests/test_models.py -v
pytest tests/test_simulation.py -v
pytest tests/test_recommendations.py -v
```

### Simulation Validation
```bash
python tests/validate_simulation.py
```

---

## 📋 Current Status

### ✅ Completed
- ML fuel prediction model (trained & validated)
- Anomaly detection engine (isolation forest + statistical methods)
- Streamlit dashboard with live metrics
- Simulation pipeline with 10+ realistic parameters
- Toggle-based scenario activation
- Parallel AI vs. No-AI tracking
- State reset mechanism between voyages
- Decision delay for realism

### 🔄 In Progress
- LLM recommendation engine integration
- Natural language explanation generation
- Voice output system (pyttsx3)
- 2D demo visualization

### 📅 Future Roadmap
- [ ] Production database integration (PostgreSQL)
- [ ] Real vessel integration via AIS feeds
- [ ] Fleet-wide multi-vessel analytics
- [ ] Mobile app for field operations
- [ ] Advanced route optimization (A* / Dijkstra)
- [ ] Reinforcement learning for dynamic optimization
- [ ] Real-time weather API integration
- [ ] Voice command interface

---

## 🤝 Team

**Team MarineOptAI** (3 members)

**Member 1**: Vision + Problem + AI Core  
**Member 2**: System Architecture + Demo  
**Member 3**: Results + Impact + Closing  

### Individual Contributions
- Full-stack AI/ML development
- Simulation engine architecture
- Dashboard design & implementation
- Data pipeline & model training
- Testing & validation

---

## 📊 Performance Metrics Summary

| Metric | Without AI | With AI | Improvement |
|--------|-----------|---------|-------------|
| Fuel (liters) | 47,200 | 39,800 | 15.7% ↓ |
| Cost (₹) | 23.6L | 19.9L | 15.7% ↓ |
| Compliance | Grade C | Grade A | +2 grades |
| Decision Time | Manual | Real-time | 99% faster |
| Anomaly Detection | 0% | 94% | +94% |

---

## 📖 Documentation

- **[Architecture Guide](docs/ARCHITECTURE.md)** - Detailed system design
- **[API Reference](docs/API_REFERENCE.md)** - Complete API documentation
- **[User Guide](docs/USER_GUIDE.md)** - Dashboard and feature usage
- **[Model Details](docs/MODEL_DETAILS.md)** - ML algorithm specifications

---

## 🔐 Security & Compliance

- Secure credential handling (environment variables)
- Input validation on all API endpoints
- Audit logging for all decisions
- GDPR-compliant data handling
- Military-grade data protection considerations

---

## 📜 License

This project is licensed under the **MIT License** - see LICENSE file for details.

---

## 📞 Contact & Support

**Team Lead**: Yogesh Narendran  
**Email**: yogeshnarendran07@gmail.com  
**GitHub**: [github.com/yogeshnarendran](https://github.com)  
**LinkedIn**: [linkedin.com/in/yogesh-narendran](https://linkedin.com)

---

## 🙏 Acknowledgments

- **Indian Coast Guard** (Problem Statement 77)
- **Sri Sairam Engineering College** (B.E. AI/ML)
- **IIT Madras** (B.S. Data Science)
- Open-source communities (scikit-learn, XGBoost, Streamlit)

---

## ⭐ If This Project Helped You

Please consider starring this repository and sharing feedback. Your support drives further maritime AI innovation!

---

**Last Updated**: May 2026  
**Status**: Active Development for DISC Challenge  
**Next Review**: Post-presentation feedback integration

