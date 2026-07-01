# 🎓 CampusConnect - College Event Management & Gamification Platform

Welcome to **CampusConnect**, a feature-rich, interactive, and gamified web application designed to supercharge student engagement and club management on college campuses. 

CampusConnect goes beyond traditional event managers by incorporating modern gamification, AI-driven recommendations, automatic sentiment feedback analysis, and professional PDF portfolio generation to help students showcase their extracurricular impact.

---

## ✨ Features

### 1. 🎮 Gamification & Student Profiles
* **Level & XP System**: Earn XP by joining clubs, registering for events, submitting feedback, and maintaining streaks. Grow from a *Newcomer (Level 1)* to a *Mythic (Level 11)* campus legend.
* **Achievements & Badges**: Unlock badges (e.g., `First Club Joined` 🏅, `Club Leader` 👑, `Streak 7` 🔥, `Social Butterfly` 🦋) as you actively participate in college life.
* **Daily Activity Streaks**: Built-in logic tracks consecutive active days to encourage daily engagement.
* **GitHub-style Contribution Heatmap**: A visual tracker on your profile displaying your activity history and event registrations.
* **Profile Completion Score**: Motivating indicators to help you complete your profile.

### 2. 🧠 Smart AI Recommendations
* **Club Recommendations**: Recommends clubs based on your hobbies and interests using keyword search and semantic matching.
* **Smart Networking**: Suggests connections with other students on campus based on shared clubs or overlapping hobbies/interests.

### 3. 📂 Clubs & Events Management
* **Explore & Create Clubs**: Browse existing clubs or establish new ones. Custom logos can be uploaded for each club.
* **Interactive Events**: Discover upcoming events filterable by difficulty (Beginner, Intermediate, Advanced) and rewarded XP.
* **Event Registrations & Countdowns**: Real-time attendee tracking and relative time countdowns for upcoming events.

### 4. 📊 Club Admin Dashboard & Analytics
* **Sentiment Analysis on Feedback**: Student feedback for clubs is automatically processed using `TextBlob` NLP to classify feelings as **Positive**, **Neutral**, or **Negative**.
* **Analytical Breakdown**: Managers can view members, event metrics, and a sentiment scorecard (positive vs. negative feedback ratio) to gauge club health.

### 5. 📄 Impact Report / Portfolio PDF Generator
* **PDF Export**: Generate a printable, professionally formatted impact report containing your level info, acquired skills, earned badges, and club memberships using `FPDF`.

---

## 🛠️ Tech Stack

* **Backend Framework**: [Flask](https://flask.palletsprojects.com/) (Python)
* **Database**: [SQLite](https://www.sqlite.org/) with [Flask-SQLAlchemy](https://flask-sqlalchemy.palletsprojects.com/) (ORM)
* **Authentication & Security**: [Flask-Login](https://flask-login.readthedocs.io/) & [Flask-Bcrypt](https://flask-bcrypt.readthedocs.io/)
* **Natural Language Processing**: [TextBlob](https://textblob.readthedocs.io/) (for sentiment analysis)
* **Document Generation**: [FPDF](https://pyfpdf.github.io/fpdf2/) (for Portfolio generation)
* **Image Processing**: [Pillow](https://python-pillow.org/)
* **Frontend**: HTML5, Vanilla CSS3 (with custom premium typography: Inter, Poppins)

---

## 📁 Repository Structure

```
CollegeEventManagement-main/
│
├── backend/                  # Backend-specific modularized code
├── instance/                 # SQLite database location (site.db)
├── static/                   # Static assets
│   ├── css/                  # Custom CSS styles (style.css)
│   ├── club_logos/           # Uploaded club logos
│   └── profile_pics/         # Uploaded user profile pictures
│
├── templates/                # Jinja2 HTML templates
│   ├── base.html             # Base layout (navbar, footer, global stats)
│   ├── home.html             # Home page (top users, events, clubs overview)
│   ├── profile.html          # Student profile & dashboard integrations
│   ├── dashboard.html        # Smart networking & club analytics dashboard
│   └── ...                   # Register, Login, Create Club, Create Event, Leaderboard
│
├── app.py                    # Main Flask application entry point
├── setup_db.py               # Database table creation script
├── seed_data.py              # Seeds initial skills, careers, and club mapping
├── clean_db.py               # Clean/wipe DB script
├── verify_profile.py         # Automated API/Profile integration check
├── requirements.txt          # Python dependencies
└── run.bat                   # Automation script for quick-start on Windows
```

---

## 🚀 Getting Started

### Prerequisites
* **Python 3.8+** installed on your system.

### One-Click Startup (Windows)
Simply double-click the `run.bat` file in the root directory. This script will automatically:
1. Create a Python virtual environment (`venv`) if it doesn't exist.
2. Activate the virtual environment.
3. Install all required dependencies from `requirements.txt`.
4. Initialize the SQLite database and seed initial data.
5. Launch the Flask development server on `http://127.0.0.1:5000`.

### Manual Startup (Cross-Platform)

1. **Clone the repository:**
   ```bash
   git clone https://github.com/your-username/CampusConnect.git
   cd CampusConnect
   ```

2. **Create and activate a virtual environment:**
   ```bash
   # Windows
   python -m venv venv
   venv\Scripts\activate

   # macOS/Linux
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Initialize and Seed the Database:**
   ```bash
   python setup_db.py
   python seed_data.py
   ```

5. **Run the Application:**
   ```bash
   python app.py
   ```
   Open your browser and navigate to `http://127.0.0.1:5000`.

---

## 🔑 Demo Credentials

To test different features immediately, log in using one of the pre-seeded accounts:

| Role / Username | Email | Password |
| :--- | :--- | :--- |
| **Club Leader / Amit** | `amit@example.com` | `password` |
| **Club Manager / Priya** | `priya@example.com` | `password` |
| **Active Student / Rahul** | `rahul@example.com` | `password` |
