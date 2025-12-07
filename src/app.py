import gradio as gr
from sentiment import get_sentiment

# Create custom CSS for better styling
custom_css = """
footer {
    display: none !important;
}
"""

# Create Gradio interface with enhanced UI
with gr.Blocks(theme=gr.themes.Citrus(), css=custom_css) as demo:
    gr.Markdown("<h1 style='text-align: center;'>🎭 Sentiment Analysis App</h1>")
    gr.Markdown("<h3 style='text-align: center;'>Analyze the sentiment of any text with a single click!</h3>")
    
    with gr.Accordion("How it works:", open=False):
        gr.Markdown("""
        ### Steps:
        1. Enter any text you want to analyze in the input box
        2. Click the "Analyze Sentiment" button
        3. View the sentiment result below
        4. Try different texts to see how sentiment changes
        
        ### Result Meanings:
        - Positive (score > 0): Text expresses positive sentiment
        - Negative (score < 0): Text expresses negative sentiment
        - Neutral (score = 0): Text is neutral
        """)
    
    with gr.Group():
        with gr.Row():
            text_input = gr.Textbox(
                placeholder="Enter your text here...",
                label="Input Text",
                lines=4,
                interactive=True
            )
            
            sentiment_output = gr.Textbox(
                label="Sentiment Result",
                interactive=False,
                lines=4
            )
        
        analyze_btn = gr.Button("Analyze Sentiment", variant="primary", scale=1)
    
    analyze_btn.click(
        fn=get_sentiment,
        inputs=text_input,
        outputs=sentiment_output
    )

if __name__ == "__main__":
    demo.launch()