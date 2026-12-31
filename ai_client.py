"""AI 呼叫層：組合指令及呼叫 Groq，另提供假的 AI。"""

import os
from config import MODEL

class GroqAI:
    def rewrite(self, original, tone):
        from dotenv import load_dotenv
        from groq import Groq

        load_dotenv()
        key = os.getenv("GROQ_API_KEY")
        if not key:
            raise RuntimeError("缺少 GROQ_API_KEY")

        client = Groq(api_key=key)
        prompt = (
            f"請以「{tone}」的語氣改寫下方自傳或申請動機，使內容通順。\n"
            "回覆格式：先寫「改寫：」再接改寫全文（可以分段）。\n"
            "全文寫完後，請提供三條修改建議，每一條獨立一行，"
            "以「建議：」開頭。不要加入其他格式標題。\n"
            "不要捏造原文沒有的經歷。\n"
            f"原文：\n{original}"
        )
        response = client.chat.completions.create(
            model=MODEL,
            messages=[{"role": "user", "content": prompt}],
        )
        return response.choices[0].message.content or ""


class FakeAI:
    """不用 API key 即可提供固定的模擬回覆，供測試使用。"""

    def __init__(self, response="改寫：這是一段修飾後的自傳。\n建議：補上具體經歷。\n建議：調整段落。\n建議：精簡文字。", error=None):
        self.response = response
        self.error = error

    def rewrite(self, original, tone):
        if self.error is not None:
            raise self.error
        return self.response
