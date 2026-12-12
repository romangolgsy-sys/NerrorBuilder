name: Build Nerror C2

on:
  push:
    branches: [ "main" ]
  workflow_dispatch:

jobs:
  build:
    runs-on: windows-latest
    steps:
    - uses: actions/checkout@v4
    - name: Set up Python
      uses: actions/setup-python@v5
      with:
        python-version: '3.11'
    - name: Install dependencies
      run: |
        pip install pyinstaller pyqt6 pysocks requests
    - name: Build Builder
      run: pyinstaller --onefile --noconsole Builder/builder.py
    - name: Build Panel
      run: pyinstaller --onefile --noconsole Server/panel.py
    - uses: actions/upload-artifact@v4
      with:
        name: Nerror-Files
        path: |
          dist/builder.exe
          dist/panel.exe
