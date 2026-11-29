
# Heart Disease Risk Prediction Dashboard
An interactive **Streamlit** dashboard for a heart disease risk prediction project
(binary classification), built for the *Programming for AI* course (Assignment 2).
The app has secure signup/login backed by a **SQLite** database with **bcrypt**
password hashing. Predictions are **simulated** at this stage; real model training
is part of the final project.
## Features
- Separate Signup and Login pages with input validation
- Passwords stored as salted bcrypt hashes (never in plain text)
- SQLite database for users and prediction history (parameterized queries)
- Dashboard pages: Home, Data Explorer (EDA), Risk Prediction, Prediction History, About
- Works with dummy data out of the box; uses the real dataset if `data/heart.csv` exists
## Dataset
**Heart Failure Prediction Dataset** from Kaggle (918 records, 11 features + target
`HeartDisease`). Dataset link: _add the exact Kaggle URL here_. Download `heart.csv` and place it in the `data/`
folder. If the file is missing, the app generates dummy data with the same columns.
## Project Structure
```
heart_risk_app/
|-- app.py # entry point
|-- requirements.txt
|-- .env.example # example configuration (copy to .env)
|-- database/db.py # SQLite connection and queries
|-- auth/auth_utils.py # validation, hashing, register/login
|-- utils/ # dataset loading and simulated risk score
|-- views/ # login, signup, home, eda, predict, history, about
`-- data/ # put heart.csv here
```
## Installation
```bash
git clone <your-repo-url>
cd heart_risk_app
python -m venv venv
venv\Scripts\activate # Windows
# source venv/bin/activate # macOS / Linux
pip install -r requirements.txt
copy .env.example .env # Windows (macOS/Linux: cp .env.example .env)
```
## Run
```bash
streamlit run app.py
```
Open http://localhost:8501, create an account on the Sign Up page, then log in.
## Security Notes
- `.env`, `*.db` and `venv/` are excluded through `.gitignore`
- Passwords are hashed with bcrypt; SQL queries use placeholders (no SQL injection)
- Login uses a generic error message and a failed-attempt limit per session
## Roadmap (Final Project)
Data preprocessing, full EDA, model training and comparison, evaluation metrics,
and replacing the simulated score with the trained model.
> Disclaimer: this project is for education only and is not a medical device.