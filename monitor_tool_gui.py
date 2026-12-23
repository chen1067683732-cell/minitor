name: Build Windows EXE

on:
  push:
    branches: [ main ]
  workflow_dispatch:

jobs:
  build:
    runs-on: windows-latest
    steps:
      - uses: actions/checkout@v4

      - uses: actions/setup-python@v5
        with:
          python-version: '3.11'

      - name: Install dependencies
        run: |
          python -m pip install --upgrade pip
          pip install pandas xlrd openpyxl pyinstaller

      - name: Build EXE
        run: |
          pyinstaller --noconfirm --onefile --windowed --name MonitorTool --hidden-import openpyxl --hidden-import xlrd --hidden-import pandas monitor_tool_gui.py

      - name: Upload artifact
        uses: actions/upload-artifact@v4
        with:
          name: MonitorTool-exe
          path: dist/MonitorTool.exe
