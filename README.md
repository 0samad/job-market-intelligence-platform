# Job Market Intelligence Platform

[![Python](https://img.shields.io/badge/Python-3.11%2B-blue)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.32-red)](https://streamlit.io/)
[![Plotly](https://img.shields.io/badge/Plotly-5.19-green)](https://plotly.com/)
[![License](https://img.shields.io/badge/License-MIT-yellow)](LICENSE)

A production-ready data analytics platform that collects, processes, and visualizes job market data to provide actionable insights into labor market trends, skill demands, salary distributions, and hiring patterns.

![Dashboard Preview](assets/dashboard_preview.png)

## Features

### Data Pipeline
- **Automated Data Collection** - Scrapes job postings from multiple sources (Kaggle datasets, Adzuna API, USAJobs)
- **Smart Deduplication** - RapidFuzz-based fuzzy matching removes duplicate job listings
- **Skill Extraction** - Regex-based skill extraction from job descriptions with 200+ skill patterns
- **TF-IDF Analysis** - Identifies key terms and phrases in job descriptions
- **N-gram Analysis** - Extracts common bigrams and trigrams

### Analytics
- **Skills Analysis** - Top skills, demand trends, growth rates, and category breakdowns
- **Salary Analysis** - Distributions, highest-paying skills, salary by location/company/experience
- **Company Analysis** - Top employers, hiring frequency, company growth tracking
- **Geographic Analysis** - Job distribution maps, remote vs onsite trends, city growth
- **Technology Analysis** - Programming languages, frameworks, cloud platforms, databases, AI/ML tools
- **Trend Analysis** - Monthly/yearly trends, moving averages, growth rates, seasonal decomposition
- **Co-occurrence Networks** - Skill relationship graphs and association rules
- **Skill Similarity** - Jaccard similarity between skills based on co-occurrence

### Machine Learning
- **Salary Prediction** - Random Forest, XGBoost, and LightGBM models
- **Feature Engineering** - Automated encoding of categorical variables and skill-based features
- **Model Comparison** - Side-by-side performance metrics (R², MAE, RMSE, MAPE)
- **Feature Importance** - Identifies key salary drivers
- **Hyperparameter Tuning** - GridSearchCV optimization

### Interactive Dashboard
- **7 Dashboard Pages** - Home, Skills, Salary, Company, Geographic, Technology, Trends, ML
- **Advanced Filters** - Multi-select filtering by skills, companies, cities, countries, work type
- **Dark Mode** - Professional dark theme with custom CSS
- **CSV Export** - Download filtered data as CSV
- **PDF Reports** - Generate summary reports
- **Responsive Design** - Works on desktop and tablet

## Architecture

```
job-market-intelligence/
├── app/                    # Application orchestration
│   ├── __init__.py
│   └── data_pipeline.py    # Main data pipeline
├── analysis/               # Analytics modules
│   ├── preprocessing.py    # Data cleaning & skill extraction
│   ├── skills_analysis.py  # Skills demand analysis
│   ├── salary_analysis.py  # Salary distribution analysis
│   ├── company_analysis.py # Employer analysis
│   ├── geographic_analysis.py
│   ├── technology_analysis.py
│   ├── trends_analysis.py  # Temporal analysis
│   ├── nlp_analysis.py     # TF-IDF & N-grams
│   └── co_occurrence.py    # Network analysis
├── dashboard/              # Streamlit dashboard
│   ├── __init__.py
│   └── app.py              # Main dashboard application
├── database/               # Database layer
│   ├── __init__.py
│   ├── connection.py       # SQLAlchemy engine & session
│   └── models.py           # ORM models
├── models/                 # Machine learning models
│   ├── __init__.py
│   ├── feature_engineering.py
│   └── salary_predictor.py
├── scraper/                # Data collection
│   ├── __init__.py
│   ├── base.py            # Abstract scraper
│   ├── kaggle_loader.py   # Kaggle dataset loader
│   ├── adzuna.py          # Adzuna API scraper
│   └── pipeline.py        # Scraper orchestration
├── utils/                  # Utility modules
│   ├── __init__.py
│   ├── config.py          # Configuration loader
│   ├── helpers.py         # Helper functions
│   └── logger.py          # Logging setup
├── tests/                  # Test suite
├── data/                   # Data directory
├── notebooks/              # Jupyter notebooks
├── assets/                 # Images & static files
├── config.yaml             # Configuration file
├── requirements.txt        # Python dependencies
├── pyproject.toml          # Project metadata
└── README.md               # This file
```

## Installation

### Prerequisites

- Python 3.11 or higher
- pip

### Setup

1. **Clone the repository**

```bash
git clone https://github.com/yourusername/job-market-intelligence.git
cd job-market-intelligence
```

2. **Create a virtual environment**

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies**

```bash
pip install -r requirements.txt
```

4. **Configure environment variables**

```bash
cp .env.example .env
# Edit .env with your API keys (optional)
```

5. **Run the data pipeline**

```bash
python run_pipeline.py
```

6. **Launch the dashboard**

```bash
streamlit run run.py
```

Or directly:

```bash
streamlit run dashboard/app.py
```

## Configuration

Edit `config.yaml` to customize:

- **Database** - Change SQLite path or switch to PostgreSQL
- **Scraper** - Enable/disable sources, set API keys
- **Analysis** - Adjust top-N thresholds and minimum frequencies
- **ML Models** - Tune hyperparameters
- **Dashboard** - Change theme and layout
- **Logging** - Set log levels and rotation

## Data Sources

| Source | Type | Status |
|--------|------|--------|
| Kaggle LinkedIn Dataset | Static CSV | Primary |
| Adzuna API | Real-time API | Optional |
| USAJobs API | Real-time API | Optional |
| Sample Data Generator | Synthetic | Fallback |

The platform includes a synthetic data generator that creates realistic sample data if no external sources are configured, ensuring the dashboard is functional out of the box.

## Dashboard Pages

### Home
KPI overview with total jobs, companies, countries, cities, average salary, skill counts, and remote work percentage. Features top skills chart and salary distribution histogram.

### Skills Analysis
- Top 50 skills horizontal bar chart
- Word cloud visualization
- Skill demand trends over time
- Fastest-growing skills
- Skill co-occurrence network graph
- Skill pair frequency analysis

### Salary Analysis
- Distribution histogram and box plot
- Salary by experience level and work type
- Highest-paying skills
- Salary by country, city, and company
- Statistical summaries (mean, median, quartiles)

### Company Analysis
- Top employers by posting volume
- Monthly hiring frequency trends for top companies
- Company growth rate analysis

### Geographic Analysis
- Jobs by country and city
- Choropleth world map
- Salary by city comparison
- Remote vs onsite distribution
- Work type trends over time

### Technology Analysis
- Category demand overview
- Programming languages, frameworks, cloud platforms
- Databases, AI/ML tools, DevOps tools
- Technology radar chart

### Trends
- Monthly job postings with 3-month moving average
- Month-over-month change bars
- Yearly trend
- Growth rate with zero-growth reference line
- Per-skill demand tracking

### Machine Learning
- Train Random Forest, XGBoost, LightGBM models
- Compare R², MAE, RMSE, MAPE across models
- Feature importance analysis
- Interactive salary predictor

## API Keys (Optional)

The platform works without any API keys using sample data or Kaggle datasets. To enable live data:

### Adzuna
1. Register at https://developer.adzuna.com/
2. Add to `.env`:
```
ADZUNA_APP_ID=your_id
ADZUNA_API_KEY=your_key
```

### USAJobs
1. Register at https://developer.usajobs.gov/
2. Add to `.env`:
```
USAJOBS_API_KEY=your_key
USAJOBS_EMAIL=your_email
```

## Running Tests

```bash
pytest
```

With coverage:

```bash
pytest --cov=app --cov=analysis --cov=utils --cov=models tests/
```

## Future Improvements

- [ ] Real-time streaming with Kafka
- [ ] PostgreSQL/MongoDB database backends
- [ ] Docker containerization
- [ ] CI/CD pipeline (GitHub Actions)
- [ ] More data sources (LinkedIn API, Indeed, Glassdoor)
- [ ] Advanced NLP with spaCy/transformers for skill extraction
- [ ] Time series forecasting (Prophet, ARIMA)
- [ ] User authentication and multi-user support
- [ ] Scheduled automated data refreshes
- [ ] REST API backend (FastAPI)
- [ ] Cloud deployment (AWS/GCP/Azure)
- [ ] Mobile-responsive dashboard
- [ ] PDF report generation with charts
- [ ] Email alerts for market changes

## Tech Stack

| Component | Technology |
|-----------|-----------|
| Language | Python 3.11+ |
| Data Processing | Pandas, NumPy, SciPy |
| Database | SQLAlchemy, SQLite |
| Machine Learning | Scikit-learn, XGBoost, LightGBM |
| NLP | TF-IDF, N-grams, Regex, RapidFuzz |
| Visualization | Plotly, Matplotlib, WordCloud, NetworkX |
| Dashboard | Streamlit |
| Scraping | Requests, BeautifulSoup4 |
| Testing | pytest |
| Configuration | YAML, python-dotenv |
| Logging | Loguru |

## License

MIT License - see [LICENSE](LICENSE) file for details.

## Author

Built with passion for data engineering and analytics.

---

*If you find this project useful, please consider giving it a star on GitHub!*
