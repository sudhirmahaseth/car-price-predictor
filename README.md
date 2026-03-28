# 🚗 Car Price Predictor AI 🤖
[![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)](https://www.python.org/)
[![Framework](https://img.shields.io/badge/Framework-Streamlit-red.svg)](https://streamlit.io/)
[![ML-Library](https://img.shields.io/badge/ML-Scikit--Learn-orange.svg)](https://scikit-learn.org/)
[![Docker](https://img.shields.io/badge/Docker-Ready-blue.svg)](https://www.docker.com/)

An **End-to-End Machine Learning** solution to estimate the resale value of used cars based on features like year, showroom price, kilometers driven, and fuel type.

---

## 🌟 Key Features
* **Accurate Predictions:** Built using the **Random Forest Regressor** algorithm.
* **Interactive UI:** Clean and modern dashboard using **Streamlit**.
* **Containerized:** Fully Dockerized with optimized `.dockerignore` (50MB+ saved).
* **CI/CD Integrated:** Automated build and test workflows via **GitHub Actions**.
* **Cloud Ready:** Image pushed to **Docker Hub** for easy deployment.

---

## 📂 Project Structure
```text
├── .github/workflows/  # CI/CD Pipeline (GitHub Actions)
├── data/               # Raw Dataset (car_data.csv)
├── app.py              # Streamlit Web Application
├── model_train.py      # ML Model Training Script
├── car_model.pkl       # Trained Model (Pickle file)
├── Dockerfile          # Container Configuration
├── .dockerignore       # Build Optimization
├── requirements.txt    # Dependencies
└── README.md           # Documentation
```
### Project Setup

#### 1. Clone the Repository
```bash
git clone https://github.com/sudhirmahaseth/Car-Price-Predictor-AI.git
cd Car-Price-Predictor-AI
```

#### 2. Create a Virtual Environment
```bash
conda create -p venv python=3.10 -y
```

#### 3. Activate the Virtual Environment
```bash
conda activate venv/
```

#### 4. Install Project Requirements
```bash
pip install -r requirements.txt
```
### 5. Train the Model
```bash
python train_model.py
```

#### 6. How to Run the Project
```bash
streamlit run app.py
```
## 🐳 Docker Deployment
```bash
docker pull saket1992/car-price-predictor:v1
docker run -p 8501:8501 saket1992/car-price-predictor:v1
```

## Docker Hub Link
https://hub.docker.com/r/saket1992/car-price-predictor

## GitHub Link
https://github.com/sudhirmahaseth/car-price-predictor

## 👤 Author
**Sudhir Mahaseth**
- **GitHub:** https://github.com/sudhirmahaseth
