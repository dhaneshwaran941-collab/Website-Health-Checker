import json
from unittest.mock import Mock, patch

import requests

from check import check_site, load_sites, save_history


def test_down_website():
    with patch(
        "check.requests.get",
        side_effect=requests.exceptions.ConnectionError("Connection failed")
    ):
        result = check_site("https://invalid-website.com")

    assert result["status"] == "DOWN"
    assert result["status_code"] == "ERROR"


def test_up_website():
    mock_response = Mock()
    mock_response.status_code = 200

    with patch("check.requests.get", return_value=mock_response):
        result = check_site("https://example.com")

    assert result["status"] == "UP"
    assert result["status_code"] == 200


def test_load_sites_skips_blank_lines(tmp_path):
    sites_file = tmp_path / "sites.txt"
    sites_file.write_text(
        "https://google.com\n\nhttps://github.com\n",
        encoding="utf-8"
    )

    result = load_sites(str(sites_file))

    assert result == [
        "https://google.com",
        "https://github.com"
    ]


def test_save_history_appends_results(tmp_path):
    history_file = tmp_path / "history.json"

    save_history(
        [{"url": "https://google.com", "status": "UP"}],
        str(history_file)
    )

    save_history(
        [{"url": "https://github.com", "status": "UP"}],
        str(history_file)
    )

    with open(history_file, "r") as file:
        history = json.load(file)

    assert len(history) == 2
    assert history[0]["url"] == "https://google.com"
    assert history[1]["url"] == "https://github.com"


def test_corrupted_history_does_not_crash(tmp_path):
    history_file = tmp_path / "history.json"
    history_file.write_text("invalid json", encoding="utf-8")

    save_history(
        [{"url": "https://google.com", "status": "UP"}],
        str(history_file)
    )

    with open(history_file, "r") as file:
        history = json.load(file)

    assert len(history) == 1