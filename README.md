🏋️ GymHub

GymHub is a personal Python/Flask project that integrates with The Gym Group's Netpulse API to retrieve gym activity and class information and present it through a simple web dashboard.

I built the project as a way of developing my skills in Python, REST APIs, automation, authentication, data handling and web development, while solving a real-world problem using my own gym activity.

🚀 What GymHub Does

GymHub connects to The Gym Group's API and:

Authenticates a gym account
Retrieves check-in history
Stores check-in data locally using SQLite
Calculates attendance statistics
Displays recent gym visits
Retrieves available gym classes
Presents the information through a Flask web interface
Allows check-in data to be synchronised with the local database
🧰 Technologies

GymHub currently uses:

Python
Flask
Requests
REST APIs
SQLite
HTML/CSS
python-dotenv
Git / GitHub
🏗️ Project Structure
GymHub/
├── api/
│   ├── auth.py
│   ├── checkins.py
│   └── classes.py
│
├── database/
│   ├── queries.py
│   ├── save_checkins.py
│   └── setup.py
│
├── static/
│   └── style.css
│
├── templates/
│   ├── classes.html
│   └── dashboard.html
│
├── app.py
├── sync.py
├── requirements.txt
├── .gitignore
└── README.md
⚙️ How It Works

At a high level, GymHub follows this process:

The Gym Group API
        ↓
Authentication
        ↓
API requests
        ↓
Check-in / class data
        ↓
SQLite database
        ↓
Flask application
        ↓
GymHub dashboard

The application separates API communication, database operations and the web interface into different modules to keep the project easier to maintain and extend.

🔐 Credentials & Security

GymHub does not store account credentials in the source code.

Credentials are loaded from environment variables using python-dotenv.

Create a .env file in the project directory containing:

GYM_USERNAME=your_email@example.com
GYM_PASSWORD=your_password

The .env file is excluded from Git using .gitignore and should never be committed to source control.

The local SQLite database is also excluded because it can contain personal check-in information.

💻 Running GymHub Locally

Clone the repository:

git clone https://github.com/xs-damage/GymHub.git
cd GymHub

Create a Python virtual environment:

python3 -m venv venv

Activate it on Linux/macOS:

source venv/bin/activate

Install the required packages:

pip install -r requirements.txt

Create your .env file with the required credentials and then start GymHub:

python app.py

The application should then be available locally at:

http://127.0.0.1:5000
🤖 Using AI During Development

AI-assisted development was used throughout GymHub as a problem-solving and development aid, rather than as a replacement for understanding the application.

I used AI to:

Explore possible implementation approaches
Help interpret API responses and errors
Troubleshoot Python and Flask issues
Investigate authentication and request behaviour
Suggest potential improvements and refactoring
Explain unfamiliar concepts during development

AI-generated suggestions were reviewed, tested and adapted before being incorporated into the project.

This iterative process was particularly useful when investigating undocumented or unexpected API behaviour.

🧠 Challenges & Learning

GymHub started as an experiment in accessing my own gym activity data and gradually developed into a larger application.

Some of the challenges encountered included:

Understanding API authentication behaviour
Handling session cookies and request headers
Investigating unsuccessful API responses
Identifying the correct endpoints and data structures
Persisting API data locally
Preventing duplicate check-in records
Separating API, database and presentation logic
Protecting credentials and personal data
Debugging issues across multiple parts of the application

Working through these problems gave me practical experience of taking a loosely defined idea and progressively turning it into a functioning application.

📈 Future Development

GymHub is an ongoing personal project. Potential future improvements include:

Improved error handling and logging
Automated testing
GitHub Actions / CI
Improved dashboard visualisations
Additional attendance statistics
Class booking and cancellation functionality
Improved configuration management
Deployment to a hosted environment
⚠️ Disclaimer

GymHub is an independent personal development project.

It is not affiliated with, endorsed by, or supported by The Gym Group or Netpulse.

The project interacts with services intended for personal use and may stop functioning if the underlying API or authentication process changes.

No credentials or personal gym activity data are included in this repository.
