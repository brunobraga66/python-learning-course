<div align="center">

<img src="./assets/readme-header.svg" alt="Python Learning Course — Developer Learning Series, Volume 01; 100 exercises, 13 modules, 10 full projects, 103 PDF pages" width="1080">

[**Practice workbook (PDF)**](./Python_Practice_Workbook.pdf) &nbsp;·&nbsp; [Course roadmap](#02--course-roadmap) &nbsp;·&nbsp; [Getting started](#03--getting-started) &nbsp;·&nbsp; [Exercise index](#06--exercise-index) &nbsp;·&nbsp; [Resources](./resources/)

</div>

---

## 01 / Overview

Build a foundation in Python through small programs, reusable functions, classes and practical command-line tools.

This repository is part of my personal learning portfolio. The aim is to build, test and refine independent solutions, using fictional engineering examples rather than production systems.

| Study format | Environment | Workbook |
| :--- | :--- | :--- |
| Self-paced · English | Python 3 | [103-page PDF](./Python_Practice_Workbook.pdf) |

**Current learning focus:** Data structures — building on fundamentals, conditions and loops.

### Practice workbook

The offline edition contains all 100 exercises, a clickable module index, hints and expected results where provided, space for notes and test evidence, and a resource guide.

**[Open the workbook](./Python_Practice_Workbook.pdf)** · [Download PDF](https://github.com/brunobraga66/python-learning-course/raw/main/Python_Practice_Workbook.pdf) · [Download course ZIP](https://github.com/brunobraga66/python-learning-course/archive/refs/heads/main.zip)

## 02 / Course roadmap

| No. | Module | Exercises | Stage |
| :---: | :--- | :---: | :--- |
| 01 | [Fundamentals](./exercises/01_Fundamentals/) | 01–11 | Foundation |
| 02 | [Conditions](./exercises/02_Conditions/) | 12–17 | Foundation |
| 03 | [Loops](./exercises/03_Loops/) | 18–22 | Foundation |
| 04 | [Data Structures](./exercises/04_Data_Structures/) | 23–27 | Core practice |
| 05 | [Functions](./exercises/05_Functions/) | 28–31 | Core practice |
| 06 | [Error Handling](./exercises/06_Error_Handling/) | 32–34 | Core practice |
| 07 | [Object-Oriented Programming](./exercises/07_OOP/) | 35–37 | Core practice |
| 08 | [File Handling](./exercises/08_File_Handling/) | 38–40 | Core practice |
| 09 | [Modules and Projects](./exercises/09_Modules_and_Projects/) | 41–44 | Core practice |
| 10 | [Applied Programming](./exercises/10_Applied_Programming/) | 45–60 | Advanced practice |
| 11 | [Testing and Reliability](./exercises/11_Testing_and_Reliability/) | 61–75 | Advanced practice |
| 12 | [Data Processing](./exercises/12_Data_Processing/) | 76–90 | Advanced practice |
| 13 | [Full Projects](./exercises/13_Full_Projects/) | 91–100 | Capstone |

## 03 / Getting started

Install [Python 3](https://www.python.org/downloads/), [Visual Studio Code](https://code.visualstudio.com/) and [Git](https://git-scm.com/).

```bash
git clone https://github.com/brunobraga66/python-learning-course.git
cd python-learning-course
python solutions/01_Fundamentals/ex1.py
```

On Linux or macOS, use `python3` if `python` is unavailable. Each exercise runs independently.

## 04 / Study workflow

| Step | Practice |
| :---: | :--- |
| 01 | Read the task in `exercises/` and identify the expected result. |
| 02 | Write an independent implementation in the matching `solutions/` file. |
| 03 | Use `resources/` where the exercise specifies an input. |
| 04 | Test normal, boundary and invalid cases; record the results. |
| 05 | Refactor for clarity and commit the improvement. |

```text
python-learning-course/
├── assets/       # README visual identity
├── exercises/    # Original task statements and hints
├── solutions/    # Independent implementations and working copies
├── resources/    # Fictional datasets and practice assets
├── Python_Practice_Workbook.pdf
└── README.md
```

[Browse solutions](./solutions/) · [Resource guide](./resources/README.md)

## 05 / Full projects

Exercises 91–100 combine multiple skills into larger practical deliverables with acceptance criteria. Selected projects:

| No. | Project |
| :---: | :--- |
| 91 | [Production dashboard](./exercises/13_Full_Projects/ex91.py) |
| 94 | [Robot path analyser](./exercises/13_Full_Projects/ex94.py) |
| 100 | [Engineering toolkit](./exercises/13_Full_Projects/ex100.py) |

[Browse all ten full projects](./exercises/13_Full_Projects/)

## 06 / Exercise index

Expand a module to browse every exercise. The original task files remain the reference.

<details>
<summary><strong>01 / Fundamentals</strong> · 11 exercises</summary>

| No. | Exercise |
| :---: | :--- |
| 01 | [Hello World](./exercises/01_Fundamentals/ex1.py) |
| 02 | [Variables](./exercises/01_Fundamentals/ex2.py) |
| 03 | [User input](./exercises/01_Fundamentals/ex3.py) |
| 04 | [Basic calculator](./exercises/01_Fundamentals/ex4.py) |
| 05 | [Temperature converter](./exercises/01_Fundamentals/ex5.py) |
| 06 | [Rectangle calculator](./exercises/01_Fundamentals/ex6.py) |
| 07 | [Salary calculator](./exercises/01_Fundamentals/ex7.py) |
| 08 | [Time converter](./exercises/01_Fundamentals/ex8.py) |
| 09 | [Industrial production calculator](./exercises/01_Fundamentals/ex9.py) |
| 10 | [Robot movement calculator](./exercises/01_Fundamentals/ex10.py) |
| 11 | [Robot movement duration](./exercises/01_Fundamentals/ex11.py) |

</details>

<details>
<summary><strong>02 / Conditions</strong> · 6 exercises</summary>

| No. | Exercise |
| :---: | :--- |
| 12 | [Even or odd](./exercises/02_Conditions/ex12.py) |
| 13 | [Number classification](./exercises/02_Conditions/ex13.py) |
| 14 | [Largest of three](./exercises/02_Conditions/ex14.py) |
| 15 | [Grade classifier](./exercises/02_Conditions/ex15.py) |
| 16 | [Robot position check](./exercises/02_Conditions/ex16.py) |
| 17 | [Safe division](./exercises/02_Conditions/ex17.py) |

</details>

<details>
<summary><strong>03 / Loops</strong> · 5 exercises</summary>

| No. | Exercise |
| :---: | :--- |
| 18 | [Counting](./exercises/03_Loops/ex18.py) |
| 19 | [Multiplication table](./exercises/03_Loops/ex19.py) |
| 20 | [Sum of numbers](./exercises/03_Loops/ex20.py) |
| 21 | [Password attempts](./exercises/03_Loops/ex21.py) |
| 22 | [Production counter](./exercises/03_Loops/ex22.py) |

</details>

<details>
<summary><strong>04 / Data Structures</strong> · 5 exercises</summary>

| No. | Exercise |
| :---: | :--- |
| 23 | [List statistics](./exercises/04_Data_Structures/ex23.py) |
| 24 | [Remove duplicates](./exercises/04_Data_Structures/ex24.py) |
| 25 | [Robot position tuple](./exercises/04_Data_Structures/ex25.py) |
| 26 | [Inventory dictionary](./exercises/04_Data_Structures/ex26.py) |
| 27 | [Alarm summary](./exercises/04_Data_Structures/ex27.py) |

</details>

<details>
<summary><strong>05 / Functions</strong> · 4 exercises</summary>

| No. | Exercise |
| :---: | :--- |
| 28 | [Reusable calculator](./exercises/05_Functions/ex28.py) |
| 29 | [Distance function](./exercises/05_Functions/ex29.py) |
| 30 | [Production capacity function](./exercises/05_Functions/ex30.py) |
| 31 | [Tolerance function](./exercises/05_Functions/ex31.py) |

</details>

<details>
<summary><strong>06 / Error Handling</strong> · 3 exercises</summary>

| No. | Exercise |
| :---: | :--- |
| 32 | [Validated number input](./exercises/06_Error_Handling/ex32.py) |
| 33 | [Robust division](./exercises/06_Error_Handling/ex33.py) |
| 34 | [Validate robot speed](./exercises/06_Error_Handling/ex34.py) |

</details>

<details>
<summary><strong>07 / Object-Oriented Programming</strong> · 3 exercises</summary>

| No. | Exercise |
| :---: | :--- |
| 35 | [Robot class](./exercises/07_OOP/ex35.py) |
| 36 | [Production counter class](./exercises/07_OOP/ex36.py) |
| 37 | [Robot subclasses](./exercises/07_OOP/ex37.py) |

</details>

<details>
<summary><strong>08 / File Handling</strong> · 3 exercises</summary>

| No. | Exercise |
| :---: | :--- |
| 38 | [Text log](./exercises/08_File_Handling/ex38.py) |
| 39 | [CSV production report](./exercises/08_File_Handling/ex39.py) |
| 40 | [JSON robot settings](./exercises/08_File_Handling/ex40.py) |

</details>

<details>
<summary><strong>09 / Modules and Projects</strong> · 4 exercises</summary>

| No. | Exercise |
| :---: | :--- |
| 41 | [Reusable geometry module](./exercises/09_Modules_and_Projects/ex41.py) |
| 42 | [Calculator application](./exercises/09_Modules_and_Projects/ex42.py) |
| 43 | [Robot path analyser](./exercises/09_Modules_and_Projects/ex43.py) |
| 44 | [Production dashboard CLI](./exercises/09_Modules_and_Projects/ex44.py) |

</details>

<details>
<summary><strong>10 / Applied Programming</strong> · 16 exercises</summary>

| No. | Exercise |
| :---: | :--- |
| 45 | [Rolling average](./exercises/10_Applied_Programming/ex45.py) |
| 46 | [Calibration](./exercises/10_Applied_Programming/ex46.py) |
| 47 | [Unit conversion](./exercises/10_Applied_Programming/ex47.py) |
| 48 | [Interpolation](./exercises/10_Applied_Programming/ex48.py) |
| 49 | [Cycle histogram](./exercises/10_Applied_Programming/ex49.py) |
| 50 | [Downtime](./exercises/10_Applied_Programming/ex50.py) |
| 51 | [Shift clock](./exercises/10_Applied_Programming/ex51.py) |
| 52 | [Coordinate transform](./exercises/10_Applied_Programming/ex52.py) |
| 53 | [Rate limiter simulation](./exercises/10_Applied_Programming/ex53.py) |
| 54 | [Batch splitting](./exercises/10_Applied_Programming/ex54.py) |
| 55 | [Quality gate](./exercises/10_Applied_Programming/ex55.py) |
| 56 | [Sequence tracking](./exercises/10_Applied_Programming/ex56.py) |
| 57 | [Priority queue simulation](./exercises/10_Applied_Programming/ex57.py) |
| 58 | [State history](./exercises/10_Applied_Programming/ex58.py) |
| 59 | [Debounce simulation](./exercises/10_Applied_Programming/ex59.py) |
| 60 | [Energy estimate](./exercises/10_Applied_Programming/ex60.py) |

</details>

<details>
<summary><strong>11 / Testing and Reliability</strong> · 15 exercises</summary>

| No. | Exercise |
| :---: | :--- |
| 61 | [Boundary tests](./exercises/11_Testing_and_Reliability/ex61.py) |
| 62 | [Invalid numbers](./exercises/11_Testing_and_Reliability/ex62.py) |
| 63 | [Zero denominator](./exercises/11_Testing_and_Reliability/ex63.py) |
| 64 | [Floating point](./exercises/11_Testing_and_Reliability/ex64.py) |
| 65 | [Empty data](./exercises/11_Testing_and_Reliability/ex65.py) |
| 66 | [Duplicate keys](./exercises/11_Testing_and_Reliability/ex66.py) |
| 67 | [Range checks](./exercises/11_Testing_and_Reliability/ex67.py) |
| 68 | [Overflow checks](./exercises/11_Testing_and_Reliability/ex68.py) |
| 69 | [Error context](./exercises/11_Testing_and_Reliability/ex69.py) |
| 70 | [Deterministic tests](./exercises/11_Testing_and_Reliability/ex70.py) |
| 71 | [Regression tests](./exercises/11_Testing_and_Reliability/ex71.py) |
| 72 | [Separation of concerns](./exercises/11_Testing_and_Reliability/ex72.py) |
| 73 | [Resource cleanup](./exercises/11_Testing_and_Reliability/ex73.py) |
| 74 | [CLI validation](./exercises/11_Testing_and_Reliability/ex74.py) |
| 75 | [Benchmark](./exercises/11_Testing_and_Reliability/ex75.py) |

</details>

<details>
<summary><strong>12 / Data Processing</strong> · 15 exercises</summary>

| No. | Exercise |
| :---: | :--- |
| 76 | [CSV import](./exercises/12_Data_Processing/ex76.py) |
| 77 | [Production total](./exercises/12_Data_Processing/ex77.py) |
| 78 | [Group by machine](./exercises/12_Data_Processing/ex78.py) |
| 79 | [Daily report](./exercises/12_Data_Processing/ex79.py) |
| 80 | [Quality metrics](./exercises/12_Data_Processing/ex80.py) |
| 81 | [CSV validation](./exercises/12_Data_Processing/ex81.py) |
| 82 | [Join data](./exercises/12_Data_Processing/ex82.py) |
| 83 | [Configuration](./exercises/12_Data_Processing/ex83.py) |
| 84 | [Alarm log](./exercises/12_Data_Processing/ex84.py) |
| 85 | [Alarm ranking](./exercises/12_Data_Processing/ex85.py) |
| 86 | [Position path](./exercises/12_Data_Processing/ex86.py) |
| 87 | [Inventory valuation](./exercises/12_Data_Processing/ex87.py) |
| 88 | [Report export](./exercises/12_Data_Processing/ex88.py) |
| 89 | [Round trip](./exercises/12_Data_Processing/ex89.py) |
| 90 | [Multi-file validation](./exercises/12_Data_Processing/ex90.py) |

</details>

<details>
<summary><strong>13 / Full Projects</strong> · 10 exercises</summary>

| No. | Exercise |
| :---: | :--- |
| 91 | [Production dashboard](./exercises/13_Full_Projects/ex91.py) |
| 92 | [Inventory manager](./exercises/13_Full_Projects/ex92.py) |
| 93 | [Alarm analysis toolkit](./exercises/13_Full_Projects/ex93.py) |
| 94 | [Robot path analyser](./exercises/13_Full_Projects/ex94.py) |
| 95 | [Quality inspection system](./exercises/13_Full_Projects/ex95.py) |
| 96 | [Maintenance scheduler](./exercises/13_Full_Projects/ex96.py) |
| 97 | [Shift report generator](./exercises/13_Full_Projects/ex97.py) |
| 98 | [Configuration manager](./exercises/13_Full_Projects/ex98.py) |
| 99 | [Data audit tool](./exercises/13_Full_Projects/ex99.py) |
| 100 | [Engineering toolkit](./exercises/13_Full_Projects/ex100.py) |

</details>

## 07 / Developer Learning Series

Independent software development courses in my learning portfolio. Volume numbers follow the published workbooks.

| Vol. | Course | Environment |
| :---: | :--- | :--- |
| 01 | **Python** · Current course | Python 3 |
| 02 | [C#](https://github.com/brunobraga66/csharp-learning-course) | .NET 10 |
| 06 | [SQL](https://github.com/brunobraga66/sql-learning-course) | PostgreSQL 15+ |
| 08 | [Algorithms & Data Structures](https://github.com/brunobraga66/algorithms-and-data-structures-learning-course) | Python 3 |
| 09 | [Structured Text](https://github.com/brunobraga66/structured-text-learning-course) | IEC 61131-3 |
| 10 | [Linux & Bash](https://github.com/brunobraga66/linux-bash-learning-course) | Bash / Linux |
| 11 | [Docker](https://github.com/brunobraga66/docker-learning-course) | Docker / Compose |
| 12 | [Git & GitHub](https://github.com/brunobraga66/git-learning-course) | Git |

---

<div align="center">

**Learn. Build. Test. Improve.**

Personal learning portfolio · [@brunobraga66](https://github.com/brunobraga66)

</div>
