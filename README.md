# Social Media Reach Analysis 📈

> A data-driven analytics pipeline to decode social media algorithms, evaluate content performance, and optimize posting strategies using machine learning.

---

## 📌 Project Overview

Navigating social media algorithms requires shifting from guesswork to data-driven strategies. This project is a comprehensive analytics tool designed to combat inconsistent engagement by evaluating user interactions and content performance.

By integrating social media REST APIs with machine learning models, this pipeline extracts critical engagement metrics and visualizes trends to help creators and brands optimize their posting strategies.

---

## 🚀 Key Features

- **Automated Data Extraction** — Integrates with social media REST APIs to securely pull and aggregate thousands of user interaction data points.
- **Data Processing & Cleaning** — Leverages Pandas to handle missing values, normalize engagement metrics, and prepare datasets for modeling.
- **Predictive Engagement Modeling** — Utilizes Scikit-learn to identify hidden patterns and key drivers behind high-performing content.
- **Interactive Visualization** — Translates complex datasets into readable, actionable insights using Plotly dashboards.

---

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| Language | Python 3.9+ |
| Data Extraction | REST APIs, `requests` |
| Data Manipulation | Pandas, NumPy |
| Machine Learning | Scikit-learn |
| Visualization | Plotly |
| Environment | `python-dotenv` |

---

## 📁 Project Structure

```
social-media-reach-analysis/
│
├── data/
│   ├── raw/                    # Raw API response data
│   └── processed/              # Cleaned & normalized data
│
├── notebooks/
│   └── exploratory_analysis.ipynb
│
├── src/
│   ├── __init__.py
│   ├── api_client.py           # REST API integration
│   ├── data_processor.py       # Cleaning & normalization
│   ├── model.py                # ML model training & evaluation
│   └── visualizer.py           # Plotly dashboard generation
│
├── tests/
│   ├── test_api_client.py
│   ├── test_data_processor.py
│   └── test_model.py
│
├── .env.example
├── .gitignore
├── requirements.txt
├── config.py
└── main.py
```

---

## ⚙️ Setup & Installation

### 1. Clone the repository

```bash
git clone https://github.com/your-username/social-media-reach-analysis.git
cd social-media-reach-analysis
```

### 2. Create and activate a virtual environment

```bash
python -m venv venv
source venv/bin/activate        # On Windows: venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

```bash
cp .env.example .env
# Fill in your API credentials in .env
```

### 5. Run the pipeline

```bash
python main.py
```

---

## 📊 Usage

```python
from src.api_client import SocialMediaAPIClient
from src.data_processor import DataProcessor
from src.model import EngagementModel
from src.visualizer import DashboardVisualizer

# Pull data
client = SocialMediaAPIClient()
raw_data = client.fetch_posts(limit=500)

# Process
processor = DataProcessor(raw_data)
clean_df = processor.clean().normalize().get_dataframe()

# Model
model = EngagementModel(clean_df)
model.train()
predictions = model.predict()

# Visualize
viz = DashboardVisualizer(clean_df, predictions)
viz.show_dashboard()
```

---

## 🔑 Environment Variables

| Variable | Description |
|---|---|
| `API_BASE_URL` | Base URL of the social media API |
| `API_KEY` | Your API access key |
| `API_SECRET` | Your API secret |
| `ACCESS_TOKEN` | OAuth access token |

---

## 🧪 Running Tests

```bash
pytest tests/ -v
```

---

## 📈 Model Details

The `EngagementModel` uses a **Random Forest Regressor** to predict engagement scores based on features such as:

- Post hour & day of week
- Content type (image, video, text)
- Hashtag count
- Caption length
- Historical follower interaction rate

Feature importance is surfaced in the Plotly dashboard.

---

## 🤝 Contributing

1. Fork the repository
2. Create your feature branch: `git checkout -b feature/your-feature`
3. Commit your changes: `git commit -m 'Add your feature'`
4. Push to the branch: `git push origin feature/your-feature`
5. Open a Pull Request

---

## 📄 License

This project is licensed under the MIT License. See [LICENSE](LICENSE) for details.
