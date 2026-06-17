Python Programming Internship — Solutions

This folder contains simple Python scripts implementing the tasks in the internship sheet. The scripts are intentionally minimal and documented so you can extend them.

Scripts overview:
- `task1_hangman.py` — Text-based Hangman game (5-word list). Run: `python3 task1_hangman.py`.
- `task2_portfolio.py` — Stock portfolio tracker. Enter symbols and quantities; uses a hardcoded `PRICES` dictionary. Optionally saves `portfolio_result.csv`.
- `task3_extract_emails.py` — Extracts email addresses from a text file. Usage: `python3 task3_extract_emails.py source.txt output.txt`.
- `task4_chatbot.py` — Simple rule-based chatbot. Type messages and see predefined replies.

Requirements and notes:
- These scripts run with Python 3.6+. No external packages required.
- `task3_extract_emails.py` expects a plaintext `source.txt` by default; it writes `emails.txt` unless a different output is supplied.
- To test quickly, create a small `source.txt` with sample email addresses.

Run examples (from workspace root):
```bash
python3 "Python Programming internship/solutions/task1_hangman.py"
python3 "Python Programming internship/solutions/task2_portfolio.py"
python3 "Python Programming internship/solutions/task3_extract_emails.py" "path/to/source.txt" "path/to/output.txt"
python3 "Python Programming internship/solutions/task4_chatbot.py"
```

Extension ideas:
- Add CLI args parsing with `argparse` for `task2_portfolio.py`.
- Persist portfolio data using `sqlite3`.
- Improve `task4_chatbot.py` by adding pattern matching or a small ML model.

Contact: services@codealpha.tech

