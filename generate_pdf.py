#!/usr/bin/env python3
"""Convert the Ultimate Coach PRD from Markdown to PDF."""

import markdown
from weasyprint import HTML

INPUT_FILE = "/root/.claude/plans/mighty-meandering-wilkes.md"
OUTPUT_FILE = "/home/user/Ultimate-Coach/Ultimate_Coach_PRD.pdf"

CSS = """
@page {
    size: A4;
    margin: 2cm;
}
body {
    font-family: 'Helvetica Neue', Helvetica, Arial, sans-serif;
    font-size: 11pt;
    line-height: 1.6;
    color: #1a1a1a;
    max-width: 100%;
}
h1 {
    font-size: 24pt;
    color: #1a1a1a;
    border-bottom: 3px solid #2c3e50;
    padding-bottom: 10px;
    margin-top: 30px;
}
h2 {
    font-size: 16pt;
    color: #2c3e50;
    border-bottom: 1px solid #bdc3c7;
    padding-bottom: 6px;
    margin-top: 24px;
}
h3 {
    font-size: 13pt;
    color: #34495e;
    margin-top: 18px;
}
ul, ol {
    margin-left: 10px;
}
li {
    margin-bottom: 4px;
}
strong {
    color: #2c3e50;
}
table {
    width: 100%;
    border-collapse: collapse;
    margin: 15px 0;
}
th, td {
    border: 1px solid #bdc3c7;
    padding: 8px 12px;
    text-align: left;
}
th {
    background-color: #2c3e50;
    color: white;
    font-weight: bold;
}
tr:nth-child(even) {
    background-color: #f8f9fa;
}
hr {
    border: none;
    border-top: 1px solid #e0e0e0;
    margin: 20px 0;
}
blockquote {
    border-left: 4px solid #2c3e50;
    padding-left: 16px;
    color: #555;
    margin: 10px 0;
}
"""

with open(INPUT_FILE, "r") as f:
    md_content = f.read()

html_content = markdown.markdown(md_content, extensions=["tables", "fenced_code"])

full_html = f"""<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<style>{CSS}</style>
</head>
<body>
{html_content}
</body>
</html>"""

HTML(string=full_html).write_pdf(OUTPUT_FILE)
print(f"PDF generated: {OUTPUT_FILE}")
