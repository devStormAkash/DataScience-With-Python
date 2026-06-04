from flask import Flask , jsonify

app = Flask(__name__)

@app.route("/")
def home():
    big_dict = {
    "name": "Akash Giri",
    "bio": "Full-stack dev | Android 🔧 | Java & Python wizard 🐍 | UI enthusiast | Learner 24x7",
    "skills": {
        "languages": ["Python", "C", "Java", "JavaScript"],
        "web": ["HTML", "CSS", "Tailwind", "Flask", "Bootstrap"],
        "android": ["Java", "XML", "Android Studio"],
        "tools": ["Git", "VS Code", "Postman"],
        "database": ["SQLite", "Firebase"]
    },
    "projects": [
        {
            "name": "MyPortfolio",
            "tech": ["HTML", "Tailwind", "Flask"],
            "description": "A personal site to showcase my skills and projects",
            "link": "https://akashgiri.dev"
        },
        {
            "name": "Task Manager App",
            "tech": ["Java", "Android"],
            "description": "An Android app to manage daily tasks with notifications",
            "link": "https://github.com/akashgiri/task-manager"
        }
    ],
    "experience": [
        {
            "role": "Backend Intern",
            "company": "CodeVerse",
            "duration": "Jan 2025 - Apr 2025",
            "tech": ["Flask", "REST APIs", "MySQL"]
        }
    ],
    "education": {
        "college": "XYZ Institute of Tech, West Bengal",
        "degree": "B.Tech in Engineering",
        "year": "2023 - 2027"
    },
    "certifications": [
        "Python for Everybody - Coursera",
        "Android Development - Udemy",
        "Frontend Basics - freeCodeCamp"
    ],
    "contact": {
        "email": "akash@example.com",
        "linkedin": "https://linkedin.com/in/akashgiri",
        "github": "https://github.com/akashgiri"
    }
}

# We can create list and pass it to make json of it
    return jsonify(big_dict)
app.run(debug=True)