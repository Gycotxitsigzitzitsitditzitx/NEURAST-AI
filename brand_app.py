#!/usr/bin/env python3
"""Apply a small NEURAST AI identity patch to the upstream llama.cpp Android demo."""
from pathlib import Path
import re
import sys

root = Path(sys.argv[1])
gradle = root / "app/build.gradle.kts"
manifest = root / "app/src/main/AndroidManifest.xml"

if not gradle.exists():
    raise SystemExit(f"Missing expected Android Gradle file: {gradle}")
if not manifest.exists():
    raise SystemExit(f"Missing Android manifest: {manifest}")

s = gradle.read_text()
s = s.replace('namespace = "com.example.llama"', 'namespace = "com.neurast.ai"')
s = s.replace('applicationId = "com.example.llama.aichat"', 'applicationId = "com.neurast.ai"')
gradle.write_text(s)

m = manifest.read_text()
# Replace only the launcher app label; Android accepts a literal label.
m = re.sub(r'android:label="[^"]*"', 'android:label="NEURAST AI"', m, count=1)
manifest.write_text(m)
print("Applied NEURAST AI application ID and launcher label.")
