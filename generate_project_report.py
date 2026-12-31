"""Render a Markdown document to a styled PDF using Edge or Chrome."""

import argparse
import os
import shutil
import subprocess
import tempfile
from pathlib import Path

import mistune


ROOT = Path(__file__).resolve().parent
SOURCE_PATH = ROOT / "project-report.md"
OUTPUT_PATH = ROOT / "reports" / "project-report.pdf"


def find_browser() -> Path:
    candidates = [
        os.environ.get("CHROME_PATH"),
        shutil.which("msedge"),
        shutil.which("chrome"),
        shutil.which("chromium"),
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
    ]
    for candidate in candidates:
        if candidate and Path(candidate).is_file():
            return Path(candidate)
    raise FileNotFoundError(
        "Install Microsoft Edge or Chrome, or set CHROME_PATH to its executable."
    )


def render_html(markdown_text: str) -> str:
    markdown = mistune.create_markdown(plugins=["table", "task_lists"])
    body = markdown(markdown_text)
    base_uri = ROOT.as_uri() + "/"
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<base href="{base_uri}">
<style>
@page {{ size: A4; margin: 16mm 15mm 17mm; }}
* {{ box-sizing: border-box; }}
body {{
  color: #23313f;
  font: 10pt/1.48 "Segoe UI", Arial, sans-serif;
  max-width: 100%;
}}
h1 {{
  color: #173b57;
  font-size: 25pt;
  line-height: 1.15;
  border-bottom: 3px solid #3e7798;
  padding-bottom: 8pt;
  margin: 0 0 12pt;
}}
h2 {{
  color: #1e5876;
  font-size: 17pt;
  line-height: 1.2;
  margin: 22pt 0 8pt;
  break-after: avoid;
}}
h3 {{
  color: #315a7d;
  font-size: 12pt;
  margin: 14pt 0 5pt;
  break-after: avoid;
}}
p, ul, ol, blockquote {{ margin: 5pt 0 9pt; }}
li {{ margin: 2pt 0; }}
blockquote {{
  border-left: 4px solid #d9a441;
  background: #fff8e8;
  padding: 7pt 10pt;
  margin: 10pt 0;
}}
table {{
  border-collapse: collapse;
  width: 100%;
  margin: 8pt 0 13pt;
  font-size: 8pt;
  break-inside: auto;
}}
thead {{ display: table-header-group; }}
tr {{ break-inside: avoid; }}
th {{
  color: white;
  background: #315a7d;
  text-align: left;
  font-weight: 600;
}}
th, td {{
  border: 1px solid #d4dde5;
  padding: 4pt 5pt;
  vertical-align: top;
}}
tbody tr:nth-child(even) {{ background: #f2f6f9; }}
img {{
  display: block;
  max-width: 100%;
  max-height: 235mm;
  object-fit: contain;
  margin: 9pt auto 13pt;
  break-inside: avoid;
}}
code {{
  font-family: Consolas, monospace;
  background: #f1f4f6;
  padding: 1pt 2pt;
}}
pre {{
  white-space: pre-wrap;
  background: #f1f4f6;
  border: 1px solid #d4dde5;
  padding: 8pt;
  font-size: 8.5pt;
}}
hr {{ border: 0; border-top: 1px solid #d4dde5; margin: 15pt 0; }}
</style>
</head>
<body>
{body}
</body>
</html>"""


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--source",
        type=Path,
        default=SOURCE_PATH,
        help="Markdown source file (defaults to project-report.md)",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=OUTPUT_PATH,
        help="PDF output file (defaults to reports/project-report.pdf)",
    )
    args = parser.parse_args()
    source_path = args.source.resolve()
    output_path = args.output.resolve()

    markdown_text = source_path.read_text(encoding="utf-8")
    html_text = render_html(markdown_text)
    browser = find_browser()
    output_path.parent.mkdir(parents=True, exist_ok=True)

    with tempfile.TemporaryDirectory(prefix="churn-report-") as temp_dir:
        temp_path = Path(temp_dir)
        html_path = temp_path / f"{source_path.stem}.html"
        profile_path = temp_path / "browser-profile"
        html_path.write_text(html_text, encoding="utf-8")
        command = [
            str(browser),
            "--headless",
            "--disable-gpu",
            "--no-pdf-header-footer",
            f"--user-data-dir={profile_path}",
            f"--print-to-pdf={output_path}",
            html_path.as_uri(),
        ]
        subprocess.run(command, check=True, timeout=180, capture_output=True, text=True)

    if not output_path.is_file() or output_path.stat().st_size < 10_000:
        raise RuntimeError(f"PDF output is missing or unexpectedly small: {output_path}")
    signature = output_path.read_bytes()[:5]
    if signature != b"%PDF-":
        raise RuntimeError(f"Generated file is not a PDF: {output_path}")

    relative_output = os.path.relpath(output_path, ROOT)
    print(f"Generated {relative_output} ({output_path.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
