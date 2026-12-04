<div align="center">

# 🐍 Python Learning Course

**From the first line of code to practical engineering projects.**

![Python](https://img.shields.io/badge/Python-3-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Exercises](https://img.shields.io/badge/Exercises-44-475569?style=for-the-badge)
![Modules](https://img.shields.io/badge/Modules-09-475569?style=for-the-badge)
![Status](https://img.shields.io/badge/Learning-In%20progress-16803C?style=for-the-badge)

[📘 Workbook](./Python_Practice_Workbook.pdf) · [🗺️ Roadmap](#-course-roadmap) · [💻 Getting started](#-getting-started)

</div>

---

## 👋 Why I built this

I want to become a better programmer by building things, not just reading about syntax. This repository is my hands-on learning journal for Python, where I work through small challenges, learn from mistakes and improve my solutions one exercise at a time.

I am especially interested in robotics and industrial automation, so many exercises connect programming fundamentals with engineering problems: production counters, Cartesian coordinates, cycle times and position tolerances.

Python is my starting point for developing strong programming habits and turning ideas into working tools. The goal is progress, not perfection.

## 📘 Practice workbook

The [complete PDF workbook](./Python_Practice_Workbook.pdf) contains 44 exercises in English, with expected outputs and hints. It can be downloaded for offline practice. All industrial scenarios use fictional data for educational purposes; they are not production or safety-control software.

## 🗺️ Course roadmap

| Module | Topics | Exercises |
| :--- | :--- | :---: |
| 🧱 [01 · Fundamentals](./exercises/01_Fundamentals/) | Variables, input, arithmetic and formatting | 01–11 |
| 🔀 [02 · Conditions](./exercises/02_Conditions/) | Decisions, comparisons and validation | 12–17 |
| 🔁 [03 · Loops](./exercises/03_Loops/) | Iteration, counters and accumulators | 18–22 |
| 📦 [04 · Data Structures](./exercises/04_Data_Structures/) | Lists, tuples and dictionaries | 23–27 |
| 🧩 [05 · Functions](./exercises/05_Functions/) | Reusable functions and parameters | 28–31 |
| 🛡️ [06 · Error Handling](./exercises/06_Error_Handling/) | Robust inputs and exceptions | 32–34 |
| 🤖 [07 · Object-Oriented Programming](./exercises/07_OOP/) | Classes, state and polymorphism | 35–37 |
| 📁 [08 · File Handling](./exercises/08_File_Handling/) | Text, CSV and JSON | 38–40 |
| 🚀 [09 · Modules & Projects](./exercises/09_Modules_and_Projects/) | Reusable code and terminal applications | 41–44 |

**Current focus:** Data structures — building on fundamentals, conditions and loops.

## 💻 Getting started

Install [Python 3](https://www.python.org/downloads/), [Visual Studio Code](https://code.visualstudio.com/) and [Git](https://git-scm.com/).

```bash
git clone https://github.com/brunobraga66/python-learning-course.git
cd python-learning-course
python solutions/01_Fundamentals/ex1.py
```

On Linux or macOS, use `python3` if `python` is unavailable. Each exercise runs independently.

## 🛠️ How I learn

1. Read the problem and identify inputs, processing and outputs.
2. Write a solution independently.
3. Test normal cases, limits and invalid inputs where appropriate.
4. Refactor for clarity and consistency.
5. Commit the improvement with Git.

## 📁 Repository structure

```text
exercises/   # Original exercise statements and starter files
solutions/   # Working copies for your implementations
```

Keep `exercises/` unchanged and write your code in the matching file under `solutions/`. Unfinished working copies are intentionally empty of solutions. [Browse working copies](./solutions/).

## 📂 Exercise index

<details>
<summary>🧱 01 · Fundamentals (11 exercises)</summary>

- [01 — Hello World](./exercises/01_Fundamentals/ex1.py)
- [02 — Variables](./exercises/01_Fundamentals/ex2.py)
- [03 — User input](./exercises/01_Fundamentals/ex3.py)
- [04 — Basic calculator](./exercises/01_Fundamentals/ex4.py)
- [05 — Temperature converter](./exercises/01_Fundamentals/ex5.py)
- [06 — Rectangle calculator](./exercises/01_Fundamentals/ex6.py)
- [07 — Salary calculator](./exercises/01_Fundamentals/ex7.py)
- [08 — Time converter](./exercises/01_Fundamentals/ex8.py)
- [09 — Industrial production calculator](./exercises/01_Fundamentals/ex9.py)
- [10 — Robot movement calculator](./exercises/01_Fundamentals/ex10.py)
- [11 — Robot movement duration](./exercises/01_Fundamentals/ex11.py)

</details>

<details>
<summary>🔀 02 · Conditions (6 exercises)</summary>

- [12 — Even or odd](./exercises/02_Conditions/ex12.py)
- [13 — Number classification](./exercises/02_Conditions/ex13.py)
- [14 — Largest of three](./exercises/02_Conditions/ex14.py)
- [15 — Grade classifier](./exercises/02_Conditions/ex15.py)
- [16 — Robot position check](./exercises/02_Conditions/ex16.py)
- [17 — Safe division](./exercises/02_Conditions/ex17.py)

</details>

<details>
<summary>🔁 03 · Loops (5 exercises)</summary>

- [18 — Counting](./exercises/03_Loops/ex18.py)
- [19 — Multiplication table](./exercises/03_Loops/ex19.py)
- [20 — Sum of numbers](./exercises/03_Loops/ex20.py)
- [21 — Password attempts](./exercises/03_Loops/ex21.py)
- [22 — Production counter](./exercises/03_Loops/ex22.py)

</details>

<details>
<summary>📦 04 · Data Structures (5 exercises)</summary>

- [23 — List statistics](./exercises/04_Data_Structures/ex23.py)
- [24 — Remove duplicates](./exercises/04_Data_Structures/ex24.py)
- [25 — Robot position tuple](./exercises/04_Data_Structures/ex25.py)
- [26 — Inventory dictionary](./exercises/04_Data_Structures/ex26.py)
- [27 — Alarm summary](./exercises/04_Data_Structures/ex27.py)

</details>

<details>
<summary>🧩 05 · Functions (4 exercises)</summary>

- [28 — Reusable calculator](./exercises/05_Functions/ex28.py)
- [29 — Distance function](./exercises/05_Functions/ex29.py)
- [30 — Production capacity function](./exercises/05_Functions/ex30.py)
- [31 — Tolerance function](./exercises/05_Functions/ex31.py)

</details>

<details>
<summary>🛡️ 06 · Error Handling (3 exercises)</summary>

- [32 — Validated number input](./exercises/06_Error_Handling/ex32.py)
- [33 — Robust division](./exercises/06_Error_Handling/ex33.py)
- [34 — Validate robot speed](./exercises/06_Error_Handling/ex34.py)

</details>

<details>
<summary>🤖 07 · Object-Oriented Programming (3 exercises)</summary>

- [35 — Robot class](./exercises/07_OOP/ex35.py)
- [36 — Production counter class](./exercises/07_OOP/ex36.py)
- [37 — Robot subclasses](./exercises/07_OOP/ex37.py)

</details>

<details>
<summary>📁 08 · File Handling (3 exercises)</summary>

- [38 — Text log](./exercises/08_File_Handling/ex38.py)
- [39 — CSV production report](./exercises/08_File_Handling/ex39.py)
- [40 — JSON robot settings](./exercises/08_File_Handling/ex40.py)

</details>

<details>
<summary>🚀 09 · Modules & Projects (4 exercises)</summary>

- [41 — Reusable geometry module](./exercises/09_Modules_and_Projects/ex41.py)
- [42 — Calculator application](./exercises/09_Modules_and_Projects/ex42.py)
- [43 — Robot path analyser](./exercises/09_Modules_and_Projects/ex43.py)
- [44 — Production dashboard CLI](./exercises/09_Modules_and_Projects/ex44.py)

</details>

## 🌐 My learning series

- 🐍 Python — **You are here**
- [💜 C#](https://github.com/brunobraga66/csharp-learning-course)
- [🦀 Rust](https://github.com/brunobraga66/rust-learning-course)
- [🗃️ SQL](https://github.com/brunobraga66/sql-learning-course)
- [🐘 PostgreSQL](https://github.com/brunobraga66/postgresql-learning-course)
- [🏭 Structured Text](https://github.com/brunobraga66/structured-text-learning-course)
- [🔌 C](https://github.com/brunobraga66/c-learning-course)
- [🧠 Algorithms & Data Structures](https://github.com/brunobraga66/algorithms-and-data-structures-learning-course)
- [⚙️ C++](https://github.com/brunobraga66/cpp-learning-course)
- [🐧 Linux & Bash](https://github.com/brunobraga66/linux-bash-learning-course)
- [🐳 Docker](https://github.com/brunobraga66/docker-learning-course)
- [🌿 Git & GitHub](https://github.com/brunobraga66/git-learning-course)

---

<div align="center">

**Learn. Build. Test. Improve. Repeat.**

A personal learning project by [@brunobraga66](https://github.com/brunobraga66).

</div>
