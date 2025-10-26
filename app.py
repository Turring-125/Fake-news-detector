from flask import Flask, render_template, request
import joblib
import requests
from bs4 import BeautifulSoup
import os
from scraper.selenium_scraper import scrape_with_selenium

app = Flask(__name__)

# Load model + vectorizer
model = joblib.load("model/fake_news_model.pkl")
vectorizer = joblib.load("model/tfidf_vectorizer.pkl")

def predict_news(news):
    data = [news]
    vect = vectorizer.transform(data)
    pred = model.predict(vect)[0]
    return "Fake News 🧨" if pred == 1 else "Real News ✅"

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    input_type = request.form.get("input_type")

    if input_type == "manual":
        title = request.form['title']
        content = request.form['content']
        news_text = title + " " + content
        result = predict_news(news_text)
        return render_template('result.html', prediction=result, title=title, content=content)

    elif input_type == "url":
        url = request.form['url']
        try:
            scraped_text = scrape_with_selenium(url)
            result = predict_news(scraped_text)
            return render_template('result.html', prediction=result, title="Scraped News", content=scraped_text)
        except Exception as e:
            return render_template('result.html', prediction="Error scraping site: " + str(e), title="", content="")

if __name__ == '__main__':
    app.run(debug=True)
