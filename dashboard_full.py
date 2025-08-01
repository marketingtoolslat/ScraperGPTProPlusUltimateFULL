
import gradio as gr
import requests

def scrape_facebook_ads(url):
    try:
        response = requests.post("http://localhost:81/scrape", json={"url": url})
        response.raise_for_status()
        data = response.json()
        return str(data)
    except Exception as e:
        return f"Error: {str(e)}"

with gr.Blocks() as demo:
    gr.Markdown("## ScraperGPT Pro++")
    url_input = gr.Textbox(label="url", placeholder="https://www.facebook.com/ads/library/...")
    output = gr.Textbox(label="output")
    submit_btn = gr.Button("Submit")
    submit_btn.click(scrape_facebook_ads, inputs=[url_input], outputs=[output])

demo.launch(server_name="0.0.0.0", server_port=7860)
