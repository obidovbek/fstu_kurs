# -*- coding: utf-8 -*-
"""HTML -> A4 PDF (Microsoft Edge headless). Ishlatish: python KT/onlayn/html2pdf.py fayl.html [...]"""
import subprocess
import sys
from pathlib import Path

EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"

for arg in sys.argv[1:]:
    h = Path(arg).resolve()
    pdf = h.with_suffix(".pdf")
    subprocess.run([EDGE, "--headless", "--disable-gpu", "--no-pdf-header-footer",
                    f"--print-to-pdf={pdf}", h.as_uri()], check=True, capture_output=True)
    print("ok", pdf)
