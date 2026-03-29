from database import SessionLocal, engine, Base
from models import Advice

Base.metadata.create_all(bind=engine)

TECH_ADVICES = [
    "Write tests before refactoring legacy code — they're your safety net.",
    "Use version control for everything, even personal projects.",
    "Don't optimize code until you've measured where the bottleneck actually is.",
    "Read the error message carefully — it usually tells you exactly what's wrong.",
    "Learn to use the debugger instead of relying solely on print statements.",
    "Keep your functions small and focused on doing one thing well.",
    "Write code for humans first, computers second.",
    "Automate repetitive tasks — if you do it twice, script it.",
    "Back up your data regularly and test your backups.",
    "Learn keyboard shortcuts for your IDE — they save hours over time.",
    "Use meaningful variable names instead of abbreviations.",
    "Don't repeat yourself — extract shared logic into reusable functions.",
    "Keep dependencies updated to avoid security vulnerabilities.",
    "Use environment variables for secrets, never hardcode them.",
    "Comment the why, not the what — the code already shows what it does.",
    "Learn SQL basics even if you use an ORM — you'll need it for debugging.",
    "Ship small changes frequently rather than big releases rarely.",
    "Use linters and formatters to maintain consistent code style.",
    "Always handle errors gracefully — don't let your app crash silently.",
    "Take breaks when stuck — your best solutions come after stepping away.",
]


def seed():
    db = SessionLocal()
    try:
        for text in TECH_ADVICES:
            db.add(Advice(text=text))
        db.commit()
        print(f"Seeded {len(TECH_ADVICES)} tech advices to the database.")
    finally:
        db.close()


if __name__ == "__main__":
    seed()
