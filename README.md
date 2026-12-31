# CS50P Python Learning Portfolio

This repository contains the user's CS50P practice work, problem-set solutions, tests, and a personal final-project workspace. It is a learning portfolio and is not an official Harvard/CS50 submission repository.

## Progress

| Course work | Status |
| --- | --- |
| Set 0 — Functions | 5/5 solutions pass local Check50 |
| Set 1 — Conditionals | 5/5 solutions pass local Check50 |
| Set 2 — Loops | 5/5 solutions pass local Check50 |
| Set 3 — Exceptions | 4/4 solutions pass local Check50 |
| Set 4 — Libraries | 6/6 solutions pass local Check50 |
| Set 5 — Unit Tests | 4 pytest suites pass; Check50 mutation stage is blocked by Python bytecode-version mismatch in this environment |
| Set 6 — File I/O | 4/4 solutions pass local Check50 |
| Set 7 — Regular Expressions | Core checks pass; Check50 mutation stage is blocked by Python bytecode-version mismatch; test files are included |
| Set 8 — OOP and Dates | Jar, Seasons, and Shirtificate pass local Check50 |
| Set 9 — Et Cetera | Original practice programs are included; no official Check50 problem-set slug |
| Set 10 — Final Project | Personal Study Log implementation and unit tests are included; required video and official submission remain pending |

See check50-results.txt for the detailed local verification report and remaining limitations.

## Running tests

Install dependencies:

    python -m pip install -r requirements.txt

Run the repository's pytest tests:

    python -m pytest -q

Official Check50 checks were run locally with the -l flag. These are local checks only; no assignment was submitted to CS50. For Set 5 and parts of Set 7, the installed Check50 test package does not include compiled mutation-test files for the Python 3.13 interpreter in this environment. The ordinary solution checks and the repository's pytest tests were run separately.

## Problem-set folders

- set1/ — Deep Thought, Bank, Extensions, Interpreter, Meal Time
- set2/ — Camel Case, Coke Machine, Nutrition Facts, Vanity Plates, Twitter
- set3/ — Fuel Gauge, Grocery List, Outdated, Taqueria
- set4/ — Adieu, Bitcoin Price Index, Emojize, Figlet, Guessing Game, Little Professor
- set5/ — Unit tests for Bank, Fuel, Plates, and Twitter
- set6/ — Lines of Code, Pizza Py, Scourgify, P-Shirt
- set7/ — Numb3rs, Regular Expressions, Watch on YouTube, Working 9 to 5, um, plus unit tests
- set8/ — Cookie Jar, Seasons of Love, Shirtificate, plus unit tests
- set9/ — Original Week 9 practice programs
- set10/ — Personal Study Log final-project workspace

## Important submission note

Passing local tests, committing to GitHub, or running Check50 with -l is not the same as submitting work through the official CS50 system. Submit50 has not been run, and the final-project video has not yet been recorded or linked.
