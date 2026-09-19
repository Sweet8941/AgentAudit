from agentaudit.frontend import render_frontend


def test_frontend_contains_deep5_campaign_controls():
    html = render_frontend()

    assert 'value="deep5"' in html
    assert 'id="campaign-budget-soft"' in html
    assert 'id="campaign-budget-hard"' in html
    assert 'value="40"' in html
    assert 'value="50"' in html
    assert 'id="campaign-use-llm"' in html
    assert 'id="campaign-confirm-paid"' in html
    assert 'value="deepseek"' in html
    assert '3 轮' in html or '3轮' in html
    assert 'Top-5' in html


def test_frontend_uses_campaign_api_and_websocket_with_polling_fallback():
    html = render_frontend()

    assert "fetch('/api/campaigns'" in html
    assert "/api/campaigns/${" in html
    assert "/ws/campaigns/${" in html
    assert "setInterval" in html
    assert "campaign-child-table" in html
    assert "campaign-events" in html


def test_frontend_explains_three_innovation_metrics():
    html = render_frontend()

    assert "证据义务图" in html
    assert "成本感知" in html
    assert "有限深度搜索" in html
    assert "MCTS" in html
    assert "Auditor" in html
    assert "Critic" in html
    assert "Judge" in html
