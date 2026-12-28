import json

from check import check_site, read_sites, save_history


def test_invalid_url_is_down():
    assert check_site("not-a-url")["status"] == "DOWN"


def test_blank_lines_are_skipped(tmp_path):
    file = tmp_path / "sites.txt"
    file.write_text("https://a.com\n\n   \nhttps://b.com\n")
    assert read_sites(file) == ["https://a.com", "https://b.com"]


def test_history_is_appended(tmp_path):
    file = tmp_path / "history.json"
    row = {"url": "u", "status": "UP", "code": 200, "ms": 1}
    save_history(str(file), [row])
    save_history(str(file), [row])
    assert len(json.loads(file.read_text())) == 2
