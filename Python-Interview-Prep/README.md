# Python & FastAPI Interview Preparation

This is a standalone Python backend/interview preparation section. JavaScript and React content remains separate.

## Structure

- [ROADMAP.md](ROADMAP.md) - 12-week Python/backend interview roadmap
- [TOPICS_CHECKLIST.md](TOPICS_CHECKLIST.md) - beginner-to-advanced mastery checklist
- [SCENARIO_INTERVIEW_QA.md](SCENARIO_INTERVIEW_QA.md) - scenario-based Python/FastAPI questions
- [SQL_INTERVIEW.md](SQL_INTERVIEW.md) - SQL, transactions, optimization, and schema scenarios
- [BEHAVIORAL_AND_CULTURE.md](BEHAVIORAL_AND_CULTURE.md) - STAR stories and role-specific interview preparation
- [PRACTICE_TRACKER.md](PRACTICE_TRACKER.md) - measurable 50-problem coding plan
- [INTERVIEW_READINESS_SCORECARD.md](INTERVIEW_READINESS_SCORECARD.md) - candidate readiness scoring
- [SQL_PRACTICE.sql](SQL_PRACTICE.sql) - runnable SQLite join/window/index exercises
- [START_HERE.md](START_HERE.md) - recommended beginner-to-advanced study plan
- [MASTER_INDEX.md](MASTER_INDEX.md) - topic and company-oriented index
- [1-Python-Fundamentals.py](1-Python-Fundamentals.py) - syntax, collections, functions, files, exceptions, OOP, and runnable practice
- [2-Advanced-Python.py](2-Advanced-Python.py) - iterators, generators, decorators, context managers, concurrency, typing, and internals
- [3-Python-Interview-QA.md](3-Python-Interview-QA.md) - frequently asked conceptual and scenario questions
- [4-Coding-Challenges.py](4-Coding-Challenges.py) - Python coding prompts and reference solutions
- [DSA/1-DSA-Python.py](DSA/1-DSA-Python.py) - common DSA patterns and interview implementations
- [FastAPI/1-FastAPI-Complete.md](FastAPI/1-FastAPI-Complete.md) - FastAPI concepts, lifecycle, security, async, databases, testing, and deployment
- [FastAPI/app.py](FastAPI/app.py) - small Pydantic/FastAPI application for local practice

## Outcome standard

This track is designed to be comprehensive, but interview outcomes depend on practice depth, communication, experience, and role level. “Near complete” means broad topic coverage and realistic drills—not guaranteed selection.

## Suggested preparation

- **Beginner:** fundamentals, collections, strings, functions, OOP, exceptions
- **Intermediate:** comprehensions, iterators, generators, decorators, modules, typing, testing
- **Advanced:** data model, descriptors/metaclasses (overview), async/concurrency, memory, profiling
- **FastAPI:** routing, validation, dependencies, async/sync choice, auth, middleware, databases, testing
- **Big 4 / MNC:** combine clean Python coding, OOP, SQL/API design, debugging, communication, and system-design trade-offs

## Run Python examples

```powershell
python "Python-Interview-Prep\1-Python-Fundamentals.py"
python "Python-Interview-Prep\2-Advanced-Python.py"
python "Python-Interview-Prep\4-Coding-Challenges.py"
```

FastAPI practice (when FastAPI and an ASGI server are installed):

```powershell
pip install fastapi "uvicorn[standard]" httpx pytest
cd Python-Interview-Prep/FastAPI
uvicorn app:app --reload
```

Run FastAPI tests from the FastAPI directory:

```powershell
pip install -r requirements.txt
pytest -q
```

The repository does not claim that dependencies or all examples have been
executed unless a real Python runtime is available and validation is reported.

