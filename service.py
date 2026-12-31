"""應用邏輯層：輸入檢查、字數計算、回覆解析及訊息。"""

from config import TONES, MIN_LENGTH, MAX_LENGTH, MAX_SUGGESTIONS


def count_characters(text):
    return sum(not char.isspace() for char in text)



def parse_response(response):
    import re

    if "改寫：" not in response:
        return None

    content = response.split("改寫：", 1)[1]
    rewritten_lines = []
    suggestions = []
    in_suggestions = False

    for line in content.splitlines():
        text = line.strip()
        text = re.sub(r"^(\d+[.、)）]|[-*•])\s*", "", text)
        text = text.strip("*# ")

        if text.startswith(("建議：", "建議:")):
            in_suggestions = True
            text = text[3:].strip("* ")

        if in_suggestions:
            if text and len(suggestions) < MAX_SUGGESTIONS:
                suggestions.append(text)
        else:
            rewritten_lines.append(line)

    return "\n".join(rewritten_lines).strip(), suggestions


def rewrite_autobiography(original, tone, ai):
    original = original or ""
    n = count_characters(original)
    if n == 0:
        return "請先貼上自傳內容。", "", []
    if n < MIN_LENGTH:
        return "內容太短，請至少寫 50 字。", "", []
    if n > MAX_LENGTH:
        return "內容太長，請在 800 字以內。", "", []
    if tone not in TONES:
        return "請選擇語氣。", "", []
    try:
        response = ai.rewrite(original, tone)
    except Exception:
        return "AI 暫時無法回應，請稍後再試。", "", []

    parsed = parse_response(response or "")
    if parsed is None:
        return "AI 回覆格式不正確，請再試一次。", "", []

    rewritten, suggestions = parsed
    length = count_characters(rewritten)
    message = f"改寫完成，共 {length} 字。"
    if length > n * 1.5:
        message += "改寫後比原文長很多，請確認內容。"
    message += "送出前請再自己讀一遍。"
    return message, rewritten, suggestions
