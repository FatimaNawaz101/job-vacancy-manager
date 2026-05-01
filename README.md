# Job Vacancy Manager 💼

A Python command-line application to manage job vacancies with persistent JSON storage.

## Features
- Add regular or contract job vacancies
- View job details and calculate total compensation
- Regular vacancies include health (10%) and travel (5%) benefits
- Contract vacancies include health benefit (10%) only
- Supported qualifications: diploma, bachelors, masters, doctorate
- Data is saved to a JSON file and persists between sessions

## How to Run
python JobVacancyApp.py

## Menu Options
| Option | Description |
|--------|-------------|
| 1 | Add a regular job vacancy |
| 2 | Add a contract job vacancy |
| 3 | Show total compensation for a job |
| 4 | Exit |

## Files
| File | Description |
|------|-------------|
| `JobVacancyApp.py` | Entry point and menu logic |
| `JobVacancy.py` | Base class for a regular job vacancy |
| `ContractJobVacancy.py` | Derived class for contract job vacancies |
| `persistVacancy.py` | Handles saving vacancies to JSON |

## Requirements
Python 3.x — no external libraries needed.