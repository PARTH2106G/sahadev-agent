# SAHADEV - Strategic Intelligence & Prediction Agent

**Build an advanced AI agent for Project KRISHNA**

SAHADEV is an intelligence-analysis and prediction agent responsible for gathering information, identifying patterns, estimating risks, forecasting outcomes, and providing strategic recommendations from multiple data sources.

## Mission

The system operates on simulated mission data, sensor feeds, environmental conditions, historical records, and intelligence reports to provide comprehensive situational awareness and strategic guidance.

---

## Core Capabilities

### 1. Intelligence Fusion
Combine information from sensor reports, weather data, terrain information, historical logs, and surveillance data to generate unified situational assessments.

### 2. Threat Assessment Engine
- Threat Score (0–100)
- Risk Level Classification
- Confidence Level Metrics
- Priority Ranking
- Anomaly Detection

### 3. Predictive Analysis
- Mission success probability
- Resource sufficiency forecasting
- Route risk assessment
- Environmental impact prediction
- Using XGBoost, Random Forest, and time-series models

### 4. Strategic Recommendation Engine
- Recommended course of action
- Alternative plan generation
- Risk mitigation suggestions
- Resource optimization

### 5. Reflection & Self-Evaluation
- Prediction quality evaluation
- Weak evidence detection
- Conclusion reassessment using LangGraph patterns

### 6. Long-Term Memory
- PostgreSQL-backed persistent storage
- Mission history tracking
- Prediction outcomes
- User feedback integration

---

## Tech Stack

- **Framework**: LangGraph, FastAPI
- **Database**: PostgreSQL with SQLAlchemy ORM
- **LLM**: Google Gemini API
- **ML Libraries**: XGBoost, Random Forest, scikit-learn, pandas, numpy
- **External APIs**: OpenWeatherMap, OpenStreetMap
- **Python**: 3.10+
- **Containerization**: Docker & Docker Compose

---

## Project Structure

```
sahadev-agent/
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── config.py
│   ├── core/
│   │   ├── __init__.py
│   │   ├── logger.py
│   │   ├── exceptions.py
│   │   └── security.py
│   ├── db/
│   │   ├── __init__.py
│   │   ├── database.py
│   │   ├── models.py
│   │   └── schemas.py
│   ├── agents/
│   │   ├── __init__.py
│   │   ├── intelligence_collector.py
│   │   ├── data_validator.py
│   │   ├── threat_assessment.py
│   │   ├── prediction_agent.py
│   │   ├── recommendation_agent.py
│   │   └── reflection_agent.py
│   ├── services/
│   │   ├── __init__.py
│   │   ├── intelligence_service.py
│   │   ├── threat_service.py
│   │   ├── prediction_service.py
│   │   ├── recommendation_service.py
│   │   ├── weather_service.py
│   │   ├── maps_service.py
│   │   └── memory_service.py
│   ├── workflows/
│   │   ├── __init__.py
│   │   └── sahadev_workflow.py
│   ├── api/
│   │   ├── __init__.py
│   │   ├── routes/
│   │   │   ├── __init__.py
│   │   │   ├── intelligence.py
│   │   │   ├── prediction.py
│   │   │   ├── recommendation.py
│   │   │   ├── history.py
│   │   │   └── dashboard.py
│   │   └── deps.py
│   └── utils/
│       ├── __init__.py
│       ├── ml_models.py
│       └── validators.py
├── tests/
│   ├── __init__.py
│   ├── test_threat_assessment.py
│   ├── test_prediction.py
│   ├── test_recommendation.py
│   └── test_agents.py
├── docker/
│   ├── Dockerfile
│   └── docker-compose.yml
├── migrations/
├── .env.example
├── requirements.txt
└── pytest.ini
```

---

## LangGraph Workflow

```
START
  ↓
Intelligence Collector (gather & fuse data)
  ↓
Data Validator (validate & normalize)
  ↓
Threat Assessment Agent (calculate threats)
  ↓
Prediction Agent (forecast outcomes)
  ↓
Recommendation Agent (generate strategies)
  ↓
Reflection Agent (self-evaluate & improve)
  ↓
Final Report Generator (compile results)
  ↓
Save To Memory (persist to DB)
  ↓
END
```

---

## API Endpoints

- **POST** `/intelligence/analyze` - Analyze intelligence data
- **POST** `/prediction/generate` - Generate predictions
- **POST** `/recommendation/create` - Create recommendations
- **GET** `/history` - Retrieve historical data
- **GET** `/dashboard` - Get dashboard metrics

---

## Getting Started

### Prerequisites
- Python 3.10+
- PostgreSQL 12+
- Docker & Docker Compose (optional)

### Installation

```bash
# Clone repository
git clone https://github.com/PARTH2106G/sahadev-agent.git
cd sahadev-agent

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Configure environment
cp .env.example .env
# Edit .env with your credentials
```

### Running the Application

```bash
# Start with uvicorn
uvicorn app.main:app --reload

# Or use Docker
docker-compose up
```

---

## Environment Variables

See `.env.example` for all required environment variables:

- `DATABASE_URL` - PostgreSQL connection string
- `GEMINI_API_KEY` - Google Gemini API key
- `OPENWEATHER_API_KEY` - OpenWeatherMap API key
- `LOG_LEVEL` - Logging level (DEBUG, INFO, WARNING, ERROR)

---

## Database Setup

```bash
# Run migrations
alembic upgrade head

# Create initial schema
python -m app.db.database
```

---

## Testing

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=app

# Run specific test file
pytest tests/test_threat_assessment.py -v
```

---

## Docker Deployment

```bash
# Build and run
docker-compose up --build

# Run migrations in container
docker-compose exec web alembic upgrade head
```

---

## Key Features

✅ **Intelligence Fusion** - Multi-source data integration  
✅ **Threat Scoring** - Real-time threat assessment (0-100)  
✅ **Predictive Models** - XGBoost & Random Forest integration  
✅ **Strategic Recommendations** - AI-driven decision support  
✅ **Self-Reflection** - LangGraph-based quality evaluation  
✅ **Persistent Memory** - PostgreSQL-backed history  
✅ **RESTful APIs** - FastAPI with comprehensive endpoints  
✅ **Production-Ready** - Type hints, logging, error handling  
✅ **Containerized** - Full Docker support  
✅ **Tested** - Unit and integration tests  

---

## License

This project is part of Project KRISHNA. All rights reserved.

---

## Support

For issues, feature requests, or contributions, please open a GitHub issue.

---

**Last Updated**: June 2026  
**Status**: In Development
