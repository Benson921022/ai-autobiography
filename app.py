"""介面層：Gradio 畫面及事件綁定。"""

import gradio as gr

from config import TONES
from ai_client import GroqAI
from service import rewrite_autobiography


def on_rewrite(original, tone):
    message, rewritten, suggestions = rewrite_autobiography(original, tone, GroqAI())
    suggestions_text = "\n".join(f"{i}. {text}" for i, text in enumerate(suggestions, 1))
    return message, rewritten, suggestions_text


def build_app():
    with gr.Blocks(title="AI 自傳修飾小幫手") as demo:
        gr.Markdown("# AI 自傳修飾小幫手")
        gr.Markdown("請輸入50至800字的自傳，選擇語氣後點擊開始改寫。")
        original = gr.Textbox(label="自傳或申請動機", lines=8)
        tone = gr.Dropdown(choices=TONES, value=TONES[0], label="語氣")
        submit = gr.Button("開始改寫", variant="primary")
        status = gr.Textbox(label="處理訊息", interactive=False)
        rewritten = gr.Textbox(label="改寫結果", lines=8, interactive=False)
        suggestions = gr.Textbox(label="修改建議", lines=4, interactive=False)
        submit.click(on_rewrite, inputs=[original, tone], outputs=[status, rewritten, suggestions])
    return demo


if __name__ == "__main__":
    build_app().launch()
