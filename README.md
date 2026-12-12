# CSV Data Organizer

A team project for learning Python, Git, testing, and collaboration. It manages student records in CSV format.

## Requirements
- Python 3.10+
- Git
- pytest

## Try it
```bash
python main.py show sample_data/students.csv
python main.py search sample_data/students.csv --name ali
python main.py filter sample_data/students.csv --min-grade 90
python main.py stats sample_data/students.csv
python main.py add sample_data/students.csv --name Noor --age 20 --grade 91
python main.py remove sample_data/students.csv --id 2
python main.py export sample_data/students.csv --output backup.csv
```

## Run tests
```bash
python -m pip install pytest
python -m pytest -v
```
GitHub Actions runs tests automatically on every push and pull request.

## Team rules
1. Each person works on a separate branch.
2. Commit small changes with meaningful messages.
3. Open a Pull Request into `main`.
4. Another teammate reviews the code.
5. Do not merge until automated tests pass.
6. Be ready to explain your own code.
