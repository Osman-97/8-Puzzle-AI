# 🧩 8-Puzzle AI Solver

This is an AI-based 8-Puzzle game built with Python and Streamlit. It uses the A* (A-Star) search algorithm to solve the puzzle automatically. 

## 🚀 Features
* **Interactive Gameplay:** Click on any tile next to the blank space to move it.
* **AI Solver:** Watch the AI solve the puzzle step-by-step using the A* algorithm with Manhattan Distance heuristic.
* **Smart Hints:** Get the best next move suggested by the AI.
* **Live Evaluation:** See the `f(n) = g(n) + h(n)` formula update in real-time as you play.
* **Modern UI:** A custom dark neon theme built with Streamlit CSS.

## 📂 Project Structure
* `app.py`: The main file that runs the Streamlit web app.
* `ai_logic.py`: Contains the A* algorithm, heuristics, and puzzle logic.
* `ui_components.py`: Contains the custom CSS and bar chart styling.
* `requirements.txt`: List of required Python libraries.

## 🛠️ How to Run Locally

1. Clone the repository or download the files.**

2. Create a virtual environment (Optional but recommended):**
```bash
python -m venv venv
# For Windows:
venv\Scripts\activate
# For Mac/Linux:
source venv/bin/activate
3. Install the required libraries:
pip install -r requirements.txt
4. Run the application:
streamlit run app.py
5. Open in Browser:
The app will automatically open in your browser at http://localhost:8501. If it doesn't open automatically, copy and paste the URL from the terminal.

