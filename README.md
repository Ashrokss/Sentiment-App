# Sentiment Analysis App

A simple web application that analyzes the sentiment of text using TextBlob and Gradio.

<img width="1366" height="603" alt="image" src="https://github.com/user-attachments/assets/8c4d2a47-5e44-4213-b05e-a0bcca06aae9" />


## Features

- Clean and intuitive web interface
- Real-time sentiment analysis
- Shows sentiment polarity score
- Classifies text as Positive, Negative, or Neutral

## Technologies Used

- Python
- TextBlob for sentiment analysis
- Gradio for the web interface

## Installation

1. Clone this repository:
```bash
git clone https://github.com/Ashrokss/Sentiment-App.git
cd sentiment-app
cd src 
```

2. Install dependencies:
```bash
uv sync
```

## Usage

1. Start the application:
```bash
uv run app.py
```

2. Open your web browser and navigate to `http://localhost:7860`
3. Enter your text in the input box
4. Click "Submit" to see the sentiment analysis result

## Project Structure

```
sentiment-app/
├── src/
│   ├── app.py         # Gradio web interface
│   └── sentiment.py   # Sentiment analysis logic
├── README.md
└── requirements.txt
```


