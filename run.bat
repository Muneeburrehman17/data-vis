@echo off
echo Installing dependencies...
pip install -r requirements.txt

echo.
echo Starting AI Finance Dashboard...
echo Open your browser and go to: http://localhost:8501
echo.

streamlit run app.py