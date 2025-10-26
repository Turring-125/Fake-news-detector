https://www.kaggle.com/datasets/saurabhshahane/fake-news-classification?resource=download

download dataset from here and create a folder called "data" and place the dataset inside data folder

install requirements in venv

folder structure

fake-news-detector/
│
├── data/
│   └── WELFake_Dataset.csv
│
├── model/
│   ├── fake_news_model.pkl
│   └── tfidf_vectorizer.pkl
│
├── scraper/
│   └── selenium_scraper.py
│
├── static/
│   └── style.css
│
├── templates/
│   ├── index.html
│   └── result.html
│
├── app.py
├── train_model.py
├── requirements.txt
└── README.md

# Flask Web Application for Data Processing and Web Scraping

This is a Flask-based web application that uses Python libraries like pandas, numpy, scikit-learn, Selenium, BeautifulSoup, requests, and joblib for data processing, machine learning, and web scraping functionality. The app can be run locally to provide an interactive web interface.

## Setup Instructions

Follow these steps to set up the project locally.

### 1. Clone the repository
```bash
git clone https://github.com/your-username/your-repo.git
cd your-repo

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On Mac/Linux:
source venv/bin/activate

#Install dependencies
#Install all required libraries using pip:

pip install flask pandas numpy scikit-learn selenium beautifulsoup4 requests joblib webdriver-manager

#Run the application
#Start the Flask app by running:

python app.py