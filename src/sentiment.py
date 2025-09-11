from textblob import TextBlob

# text = str(input("Enter your text :"))


def get_sentiment(text):
    blob = TextBlob(text)
    sentiment_score = blob.sentiment.polarity

    if sentiment_score > 0:
        return f"Positive({sentiment_score})"
    elif sentiment_score < 0:
        return f"Negative({sentiment_score})"
    else:
        return f"Neutral({sentiment_score})"


# print(get_sentiment(text))
