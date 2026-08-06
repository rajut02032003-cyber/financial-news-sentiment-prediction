# 📈 Financial News Sentiment Prediction using BERT

## Project Overview

Financial News Sentiment Prediction is a Natural Language Processing (NLP) project that classifies financial news into one of three sentiment categories:

* 📉 Bearish
* 📈 Bullish
* 😐 Neutral

The project uses a fine-tuned **BERT (Bidirectional Encoder Representations from Transformers)** model from the Hugging Face Transformers library to predict the sentiment of financial news articles. An interactive **Streamlit** web application allows users to enter financial news and receive instant sentiment predictions.

---

## Features

* Fine-tuned BERT model for financial sentiment analysis
* Predicts **Bearish**, **Bullish**, and **Neutral** sentiments
* Interactive Streamlit web application
* Fast and accurate sentiment prediction
* Easy-to-use user interface
* Ready for deployment on Streamlit Community Cloud

---

## Technologies Used

* Python
* Streamlit
* PyTorch
* Hugging Face Transformers
* Tokenizers
* Safetensors
* Git & GitHub

---

## Project Structure

```text
financial_news_sentiment_pridiction/
│
├── README.md
├── requirements.txt
├── data/
│
├── notebook/
│   └── Financial_News_Sentiment_Prediction.ipynb
│
└── financial_sentiment_model/
    ├── app.py
    ├── config.json
    ├── model.safetensors
    ├── tokenizer.json
    ├── tokenizer_config.json
    ├── special_tokens_map.json
    └── vocab.txt
```

---

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_GITHUB_USERNAME/financial-news-sentiment-prediction.git
```

### 2. Navigate to the project directory

```bash
cd financial_news_sentiment_pridiction
```

### 3. Install the required packages

```bash
pip install -r requirements.txt
```

---

## Run the Application

Since the Streamlit application is inside the **financial_sentiment_model** folder, run:

```bash
streamlit run financial_sentiment_model/app.py
```

After running the command, Streamlit will open the application in your web browser.

---

## How It Works

1. Enter a financial news headline or article.
2. The text is tokenized using the BERT tokenizer.
3. The fine-tuned BERT model processes the input.
4. The model predicts one of the following sentiments:

   * Bearish
   * Bullish
   * Neutral
5. The prediction is displayed on the Streamlit interface.

---

## Example

### Input

```
Apple reports record quarterly profits and raises future guidance.
```

### Output

```
Bullish
```

---

## Model Information

* **Model:** BERT (Hugging Face Transformers)
* **Framework:** PyTorch
* **Task:** Financial News Sentiment Classification
* **Classes:**

  * Bearish
  * Bullish
  * Neutral

---

## Future Improvements

* Display prediction confidence scores
* Support batch predictions from CSV files
* Integrate live financial news APIs
* Add charts and sentiment visualizations
* Deploy using Docker
* Improve UI with custom themes

---

## Author

**Manish Panghal**

---

## License

This project is created for educational and learning purposes.

---

## Acknowledgements

* Hugging Face Transformers
* PyTorch
* Streamlit
* Open Source NLP Community
