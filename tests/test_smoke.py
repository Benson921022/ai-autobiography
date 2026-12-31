from ai_client import FakeAI
from service import rewrite_autobiography


def test_rewrite_success():
    original = "我是資訊管理學系的學生。" * 10
    message, rewritten, suggestions = rewrite_autobiography(
        original, "正式", FakeAI()
    )

    assert "改寫完成" in message
    assert rewritten
    assert len(suggestions) == 3
