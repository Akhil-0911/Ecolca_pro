# 🚀 Zero-Gap AI LCA – Intelligent Life Cycle Assessment for Sustainable Metal Industries

![License](https://img.shields.io/badge/license-MIT-blue.svg)
![Python](https://img.shields.io/badge/python-3.10+-blue.svg)
![React](https://img.shields.io/badge/react-18.2-blue.svg)
![Status](https://img.shields.io/badge/status-70%25%20Complete-yellow.svg)

---

## 📌 Project Overview

**Zero-Gap AI LCA** is an AI-powered Life Cycle Assessment (LCA) platform designed to help the metal, mining, and manufacturing industries measure, analyze, and improve their environmental performance.

Traditional LCA methods are slow, manual, and heavily dependent on complete datasets, which are often unavailable in real-world industrial environments. This platform solves that problem by using **Artificial Intelligence** to detect and fill data gaps, making sustainability analysis **faster, smarter, and more accessible**.

The system can generate complete LCA reports in **minutes instead of months** while maintaining high accuracy, supporting industries in making informed decisions for a greener and more circular future.

---

## 🎯 Key Objectives

- ✅ Eliminate slow, manual Life Cycle Assessment processes
- ✅ Automatically detect and fill missing environmental data
- ✅ Enable fast and accurate sustainability reporting
- ✅ Support circular economy decisions
- ✅ Make LCA tools accessible to non-experts

---

## ⚙️ Core Features

### ✅ AI-Powered Data Gap Detection

The system identifies missing or incomplete data in the input and intelligently fills the gaps using trained AI models.

### ✅ Instant LCA Calculation

Automatically calculates:
- **Carbon footprint**
- **Energy consumption**
- **Water footprint**
- **Circularity score**

### ✅ Scenario Comparison

Allows users to compare:
- Traditional production methods
- Circular or sustainable alternatives

### ✅ User-Friendly Dashboard

An easy-to-use web interface that displays:
- Environmental impact scores
- Graphs and reports
- Optimization suggestions

### ✅ Continuous Learning System

The AI model continuously improves its accuracy based on new data and reports generated.

---

## 🛠️ Technology Stack

### Frontend
- **React.js** - Modern UI framework
- **Tailwind CSS** - Utility-first styling
- **Vite** - Fast build tool

### Backend
- **Flask** - Lightweight Python web framework
- **Flask-CORS** - Cross-Origin Resource Sharing
- **Python 3.10+** - Core programming language

### Database
- **MySQL** - Relational database management
- **JSON** - Data storage and exchange

### AI & Machine Learning
- **scikit-learn** - Machine learning library
- **pandas** - Data manipulation
- **numpy** - Numerical computing
- **XGBoost** - Gradient boosting
- **LightGBM** - Light gradient boosting
- **PyTorch** - Deep learning framework
- **Transformers** - NLP and LLM integration

### AI Architecture
- Multi-Agent System (R-Zero concept)
- Predictive modeling
- Intelligent data estimation
- Linear Regression
- Random Forest
- Neural Networks

---

## 🔁 System Workflow

```
1. User logs into the platform
   ↓
2. Industrial process data is entered
   ↓
3. System checks for missing information
   ↓
4. AI fills the data gaps
   ↓
5. LCA calculations are performed
   ↓
6. Results and recommendations are displayed on the dashboard
   ↓
7. Report is generated for download or compliance use
```

**This entire flow replaces what usually takes months with a process that completes within minutes.**

---

## 📊 Accuracy & Performance

- ✅ **Over 85% prediction accuracy** even with incomplete data
- ✅ **Adaptive computational usage** (saves CPU & memory)
- ✅ **Scalable architecture** for large industrial use
- ✅ **Suitable for both small and large plants**

### Model Performance

**Aluminum Models:**
- Environmental Efficiency: R² = 0.707 - 0.90
- Circularity Metrics: R² = 0.73 - 0.87
- Process Classification: 85%+ accuracy

**Copper Models:**
- Environmental Efficiency: R² = 0.98 - 0.9999
- Circularity Metrics: R² = 0.95 - 0.99
- Process Classification: 90%+ accuracy

---

## 🌍 Impact & Benefits

- 🚀 **Reduces LCA processing time** from months to minutes
- 💰 **Cuts compliance and analysis costs** up to 50%
- 📊 **Promotes data-driven sustainability decisions**
- ♻️ **Supports global circular economy initiatives**
- 🏭 Can be used in **mining, metallurgy, energy, and manufacturing sectors**

---

## 🚀 Quick Start

### Prerequisites

- Python 3.10 or higher
- Node.js 16+ and npm
- Git

### Installation

1. **Clone the repository**
```bash
git clone https://github.com/Akhil-0911/Ecolca_pro.git
cd Ecolca_pro
```

2. **Set up Python virtual environment**
```bash
python -m venv .venv
.venv\Scripts\Activate.ps1  # Windows
source .venv/bin/activate    # Linux/Mac
```

3. **Install Python dependencies**
```bash
pip install -r backend/requirements.txt
```

4. **Install frontend dependencies**
```bash
cd frontend/ecolca_pro
npm install
```

### Running the Application

#### Option 1: Start Everything with One Command

```bash
python scripts/start_backends.py
```

This will start:
- Aluminum backend on `http://localhost:5000`
- Copper backend on `http://localhost:5001`

Then in a new terminal:
```bash
cd frontend/ecolca_pro
npm run dev
```

Frontend will be available at `http://localhost:3000`

#### Option 2: Start Components Separately

**Backend (Aluminum):**
```bash
cd backend/aluminum
python app.py
```

**Backend (Copper):**
```bash
cd backend/copper
python app.py
```

**Frontend:**
```bash
cd frontend/ecolca_pro
npm run dev
```

---

## 📁 Project Structure

```
Ecolca_pro/
├── backend/
│   ├── main.py                    # Central backend launcher
│   ├── requirements.txt           # Python dependencies
│   ├── aluminum/
│   │   ├── app.py                # Aluminum LCA API
│   │   └── models/               # Trained ML models
│   ├── copper/
│   │   ├── app.py                # Copper LCA API
│   │   └── models/               # Trained ML models
│   └── shared/
│       ├── llm_enhancer.py       # LLM enhancement module
│       └── ai_models/            # AI model utilities
├── frontend/
│   └── ecolca_pro/
│       ├── src/
│       │   ├── components/       # React components
│       │   ├── pages/            # Page components
│       │   ├── services/         # API services
│       │   └── styles/           # CSS styles
│       ├── public/               # Static assets
│       └── package.json          # Frontend dependencies
├── models/
│   ├── aluminum/                 # Aluminum ML models
│   └── copper/                   # Copper ML models
├── data/
│   ├── aluminum_lca_data/        # Aluminum datasets
│   └── copper_lca_data/          # Copper datasets
├── scripts/
│   ├── start_backends.py         # Backend launcher script
│   └── data_collector.py         # Data collection utility
├── .gitignore                    # Git ignore rules
├── README.md                     # Project documentation
└── WEB_TESTING_GUIDE.md          # Testing instructions
```

---

## 🔌 API Documentation

### Aluminum LCA API

**Endpoint:** `POST http://localhost:5000/api/submit-solution`

**Request Body:**
```json
{
  "productionScale": 1000,
  "energyEfficiency": 85,
  "scrapRatio": 90,
  "recyclingRate": 75,
  "wasteRatio": 8,
  "energyRecoveryRate": 65,
  "secondaryMaterialFraction": 75,
  "materialEfficiency": 92,
  "totalInputs": 1000,
  "totalOutputs": 920,
  "waterUsage": 120,
  "emissionFactor": 1.8,
  "energySource": "Renewable",
  "processComplexity": 3,
  "technologyLevel": 4,
  "regulatoryCompliance": 95,
  "supplyChainTransparency": 85
}
```

**Response:**
```json
{
  "model_predictions": {
    "environmental_efficiency": 0.4389,
    "circularity_metrics": {
      "circularity_index": 0.85,
      "material_recovery_rate": 0.75
    }
  },
  "lca_metrics": {
    "carbon_footprint": 422.5,
    "energy_consumption": 2546639.0,
    "water_usage": 120.0
  },
  "evaluation": {
    "overall_score": 64.45
  }
}
```

### Copper LCA API

**Endpoint:** `POST http://localhost:5001/api/submit-solution`

**Request Body:**
```json
{
  "productionScale": 800,
  "energyEfficiency": 78,
  "scrapRatio": 85,
  "recyclingRate": 70,
  "wasteRatio": 10,
  "energyRecoveryRate": 60,
  "secondaryMaterialFraction": 70,
  "materialEfficiency": 88,
  "totalInputs": 800,
  "totalOutputs": 704,
  "waterUsage": 150,
  "emissionFactor": 2.5,
  "location": "urban",
  "energySource": "renewable",
  "processComplexity": 3,
  "technologyLevel": 4,
  "regulatoryCompliance": 90,
  "supplyChainTransparency": 80
}
```

---

## 🧪 Testing

Refer to **[WEB_TESTING_GUIDE.md](./WEB_TESTING_GUIDE.md)** for comprehensive testing instructions with exact test values and expected results.

### Quick API Health Check

```bash
curl http://localhost:5000/health
curl http://localhost:5001/health
```

---

## 🔓 Expandability

The system is designed to be **modular**, meaning:

- ✅ New industries can be added easily
- ✅ Additional AI models can be plugged in
- ✅ APIs allow ERP/MES system integration
- ✅ Web and mobile versions are possible
- ✅ Cloud deployment ready

---

## 📈 Current Status

**Prototype is approximately 70% completed**

### ✅ Completed Components
- Core AI models trained and deployed
- Dual backend system (Aluminum & Copper)
- React frontend with Tailwind UI
- API endpoints and data validation
- LCA calculation engine
- Data gap detection logic
- Dashboard structure

### 🚧 In Progress
- Advanced visualization features
- User authentication system
- Report generation module
- Performance optimization
- Mobile responsiveness improvements

---

## 👨‍💻 Future Enhancements (Planned)

### Phase 1 (Next 3 months)
- [ ] Real-time IoT sensor data integration
- [ ] Automatic regulatory compliance checking
- [ ] Enhanced data visualization

### Phase 2 (6 months)
- [ ] Carbon credit calculation
- [ ] Multilingual support (Hindi, Spanish, Chinese)
- [ ] Mobile app version (React Native)

### Phase 3 (12 months)
- [ ] Blockchain-based report verification
- [ ] Advanced AI models (GPT integration)
- [ ] Enterprise ERP integration
- [ ] Multi-industry support expansion

---

## 🤝 Contributing

We welcome contributions! Please follow these steps:

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

---

## 👥 Team

**Smart India Hackathon 2025 - Team EcoLCA Pro**

For questions or support, please open an issue on GitHub.

---

## 🙏 Acknowledgments

- Smart India Hackathon 2025
- Indian metal and mining industry partners
- Open-source AI/ML community
- Environmental sustainability researchers

---

**Built with ❤️ for a sustainable future**
