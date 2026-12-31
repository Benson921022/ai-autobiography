from ai_client import FakeAI
from service import rewrite_autobiography, count_characters


def test_empty_input():
    result = rewrite_autobiography("   ", "正式", FakeAI())
    assert result[0] == "請先貼上自傳內容。"


def test_too_short():
    result = rewrite_autobiography("字" * 49, "正式", FakeAI())
    assert result[0] == "內容太短，請至少寫 50 字。"


def test_too_long():
    result = rewrite_autobiography("字" * 801, "正式", FakeAI())
    assert result[0] == "內容太長，請在 800 字以內。"


def test_invalid_tone():
    result = rewrite_autobiography("字" * 50, "錯誤語氣", FakeAI())
    assert result[0] == "請選擇語氣。"


def test_ai_failure():
    ai = FakeAI(error=RuntimeError("AI error"))
    result = rewrite_autobiography("字" * 50, "正式", ai)
    assert result[0] == "AI 暫時無法回應，請稍後再試。"


def test_invalid_ai_response():
    ai = FakeAI("錯誤格式")
    result = rewrite_autobiography("字" * 50, "正式", ai)
    assert result[0] == "AI 回覆格式不正確，請再試一次。"


def test_success_message():
    ai = FakeAI("改寫：測試成功\n建議：精簡文字")
    message, rewritten, suggestions = rewrite_autobiography(
        "字" * 50, "正式", ai
    )
    assert "改寫完成" in message
    assert "送出前請再自己讀一遍。" in message
    assert rewritten == "測試成功"
    assert suggestions == ["精簡文字"]


def test_long_rewrite_warning():
    ai = FakeAI("改寫：" + "字" * 76)
    result = rewrite_autobiography("字" * 50, "正式", ai)
    assert "改寫後比原文長很多，請確認內容。" in result[0]


def test_maximum_suggestions():
    ai = FakeAI("改寫：測試\n建議：一\n建議：二\n建議：三\n建議：四")
    result = rewrite_autobiography("字" * 50, "正式", ai)
    assert result[2] == ["一", "二", "三"]


def test_character_count():
    assert count_characters("甲 乙\n丙\t") == 3


def test_new_tones():
    for tone in ["簡潔", "熱情", "謙虛", "自信"]:
        result = rewrite_autobiography("字" * 50, tone, FakeAI())
        assert "改寫完成" in result[0]
