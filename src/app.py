import gradio as gr
from src.sentiment import get_sentiment

# Create Gradio interface
iface = gr.Interface(
    fn=get_sentiment,
    inputs=gr.Textbox(placeholder="Enter your text here..."),
    outputs=gr.Textbox(),
    title="Sentiment Analysis App",
    description="Enter some text to analyze its sentiment (positive, negative, or neutral)",
    theme="default"
)

if __name__ == "__main__":
    iface.launch()