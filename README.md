# 🎮 Rock Paper Scissor

A simple Rock-Paper-Scissor game built in Python, available in two versions:
- A classic command-line (CLI) version
- An interactive web UI built with Streamlit

## Features
- Play against the computer, which picks randomly
- Clean win/loss/tie logic
- Streamlit version includes clickable buttons, emojis, and live score tracking

## Project Structure
rock-paper-scissor-python/
├── Rock_Paper_scissor.py     # CLI version
├── rps_streamlit_app.py      # Streamlit web UI version
├── requirements.txt          # Dependencies for Streamlit version
└── README.md

## How to Run

### CLI Version
```bash
python Rock_Paper_scissor.py
```
Then type `Rock`, `Paper`, or `Scissor` when prompted.

### Streamlit Web Version
1. Install dependencies:
```bash
   pip install -r requirements.txt
```
2. Run the app:
```bash
   streamlit run rps_streamlit_app.py
```
3. It will open in your browser automatically (usually at `http://localhost:8501`).

## Tech Stack
- Python 3
- Streamlit (for the web UI)

## Author
Built by [Your Name] as a mini Python project.
