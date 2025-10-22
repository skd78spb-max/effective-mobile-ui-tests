def test_simple():
    assert 1 + 1 == 2

def test_playwright(page):
    page.goto("https://example.com")
    assert "Example" in page.title()