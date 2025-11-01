import os
from pathlib import Path

def test_url(page, config):

    # Browse and validate URL
    page.goto(config["target_url"])
    current_url = page.url
    assert config["validation_string"].lower() in current_url.lower()

    # Pick output path: ENV wins, otherwise config.json
    output_path_str = os.getenv("OUTPUT_FILE", config["output_file"])
    out_path = Path(output_path_str)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(current_url + "\n", encoding="utf-8")

    print(f"[INFO] Current URL: {current_url}")
    print(f"[INFO] Written to: {out_path.resolve()}")
