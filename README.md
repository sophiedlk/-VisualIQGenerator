# VisualIQGenerator



**A Rule-Based Visual Intelligence and Mathematical Reasoning Question Generator**



![Python](https://img.shields.io/badge/Python-3.11-blue)

![Flask](https://img.shields.io/badge/Framework-Flask-lightgrey)

![Tests](https://img.shields.io/badge/Tests-566%20passing-brightgreen)

![License](https://img.shields.io/badge/License-MIT-green)

![Status](https://img.shields.io/badge/Status-In%20Development-orange)



## Project Overview



VisualIQGenerator is an ongoing undergraduate capstone project developed as part of my Computer Engineering studies.



The project aims to develop a rule-based system capable of dynamically generating visual intelligence and mathematical reasoning questions for students, particularly those preparing for gifted and advanced mathematics assessments.



Unlike traditional question-bank applications, VisualIQGenerator focuses on **generating new questions through explicit algorithms and predefined logical rules**, rather than retrieving questions from a fixed collection.



The system is designed around several independent components, including question generation, answer solving, option generation, validation, and visual rendering.



**Project Status: Active Development**



This project is not yet complete and has not yet been submitted or presented as a final undergraduate project. Its core components have been implemented and tested, but further development, testing, refinement, documentation, and academic evaluation remain.



## Project Goals



The main goals of VisualIQGenerator are:



- Develop a rule-based question-generation engine.

- Generate visual and mathematical reasoning questions dynamically.

- Support multiple question categories and difficulty levels.

- Implement independent solvers to verify generated answers.

- Validate questions and answer options programmatically.

- Render visual questions using SVG.

- Provide a web-based environment for students.

- Build a modular and extensible architecture that supports future question types.



## Implemented Features



The following components have been implemented:



### 1. Question Generation



The generation engine currently supports several categories:



- **Rotation and Symmetry:** Visual rotation patterns and symmetry-based reasoning.

- **Counting Questions:** Questions involving counting objects and visual properties.

- **Number Sequences:** Mathematical sequences generated through explicit rules.

- **Visual Matrices:** 2Ã—2 matrix-based reasoning questions.

- **Geometric Patterns:** Patterns involving horizontal, vertical, and diagonal lines.

- **Composite Rules:** Questions combining multiple visual or mathematical properties.



### 2. Difficulty Levels



Question generation supports three difficulty levels:



- Easy

- Medium

- Hard



The complexity of the generated patterns and rules varies according to the selected difficulty.



### 3. Independent Solvers



Separate solver modules analyze generated questions and determine their expected answers.



This separation allows answer verification without relying exclusively on the original generation process.



### 4. Answer Option Generation



The system generates multiple-choice options, including the correct answer and alternative choices.



Dedicated option-generation modules are implemented for different question categories.



### 5. Question Validation



Validation modules check generated questions and their answer options.



The validation layer is designed to identify inconsistencies and invalid question structures before presentation.



### 6. SVG Rendering



Visual questions are rendered programmatically using SVG.



Separate rendering modules handle general visual figures and geometric line patterns.



### 7. Web Application



A Flask-based web application provides:



- Student entry and session management.

- Question presentation.

- Answer submission.

- Question navigation.

- Student results.

- Leaderboard functionality.



The web interface is still under development and may require further refinement.



## System Architecture



VisualIQGenerator uses a modular architecture that separates the main responsibilities of the system.



```text

VisualIQGenerator/

â”‚

â”œâ”€â”€ app.py

â”‚

â”œâ”€â”€ engine/

â”‚   â”œâ”€â”€ generator.py

â”‚   â”œâ”€â”€ rules.py

â”‚   â”œâ”€â”€ composite_rules.py

â”‚   â”œâ”€â”€ option_generator.py

â”‚   â”œâ”€â”€ solver.py

â”‚   â”œâ”€â”€ validator.py

â”‚   â”‚

â”‚   â”œâ”€â”€ matrix_generator.py

â”‚   â”œâ”€â”€ matrix_option_generator.py

â”‚   â”œâ”€â”€ matrix_solver.py

â”‚   â”œâ”€â”€ matrix_validator.py

â”‚   â”‚

â”‚   â”œâ”€â”€ geometry_generator.py

â”‚   â”œâ”€â”€ geometry_option_generator.py

â”‚   â”œâ”€â”€ geometry_solver.py

â”‚   â”œâ”€â”€ geometry_validator.py

â”‚   â”‚

â”‚   â”œâ”€â”€ results.py

â”‚   â””â”€â”€ storage.py

â”‚

â”œâ”€â”€ renderer/

â”‚   â”œâ”€â”€ svg_renderer.py

â”‚   â””â”€â”€ geometry_renderer.py

â”‚

â”œâ”€â”€ templates/

â”‚   â”œâ”€â”€ index.html

â”‚   â”œâ”€â”€ start.html

â”‚   â””â”€â”€ leaderboard.html

â”‚

â”œâ”€â”€ static/

â”‚   â””â”€â”€ style.css

â”‚

â”œâ”€â”€ data/

â”‚

â”œâ”€â”€ tests/

â”‚

â”œâ”€â”€ web/

â”‚

â”œâ”€â”€ requirements.txt

â”œâ”€â”€ pytest.ini

â”œâ”€â”€ LICENSE

â””â”€â”€ README.md

```



### Main Components



| Component | Responsibility |

|---|---|

| `app.py` | Flask application and web routes |

| `engine/` | Question generation, logical rules, solvers, validators, and data management |

| `renderer/` | Programmatic SVG generation |

| `templates/` | HTML pages for the web application |

| `static/` | Frontend styling |

| `tests/` | Automated unit and integration tests |

| `data/` | Runtime data storage |

| `web/` | Additional frontend files |



## Question Generation Workflow



The general question-generation pipeline follows these stages:



1. **Category Selection:** Select a question category.

2. **Difficulty Selection:** Determine the desired difficulty level.

3. **Rule Selection:** Choose the underlying logical or mathematical rule.

4. **Question Generation:** Generate the question using the selected rule.

5. **Answer Generation:** Determine the correct answer.

6. **Option Generation:** Create alternative multiple-choice answers.

7. **Independent Solving:** Use the solver module to analyze the question.

8. **Validation:** Check the question and answer options for consistency.

9. **Visual Rendering:** Render the question as SVG when applicable.

10. **Presentation:** Display the question through the web application.



The separation of these stages is intended to improve maintainability, testability, and future extensibility.



## Technologies Used



| Technology | Purpose |

|---|---|

| Python 3.11 | Core development language |

| Flask | Web application framework |

| HTML5 | Web page structure |

| CSS3 | Interface styling |

| SVG | Programmatic visual rendering |

| Pytest | Automated testing |

| pytest-cov | Test coverage analysis |

| Git | Version control |



## Installation and Setup



### Prerequisites



- Python 3.11 or a compatible Python version.

- Git.

- A terminal or command-line interface.



### 1. Clone the Repository



```bash

git clone https://github.com/sophiedlk/-VisualIQGenerator.git

cd -VisualIQGenerator

```



### 2. Create a Virtual Environment



```bash

python -m venv .venv

```



### 3. Activate the Environment



**Windows PowerShell:**



```powershell

.\.venv\\Scripts\\Activate.ps1

```



**macOS / Linux:**



```bash

source .venv/bin/activate

```



### 4. Install Dependencies



```bash

python -m pip install -r requirements.txt

```



## Running the Application



Start the Flask application:



```bash

python app.py

```



Open your browser and navigate to:



```text

http://127.0.0.1:5000

```



The application currently uses Flask's development server. It is not yet configured as a production deployment.



## Running Tests



The project includes automated unit and integration tests covering generation logic, solvers, validators, option generation, rendering, storage, and other components.



Run the test suite:



```bash

python -m pytest -q

```



Run tests with coverage:



```bash

python -m pytest --cov=engine --cov=renderer --cov-report=term-missing

```



**Latest recorded test result: 566 passed.**



Test results may change as the project continues to evolve.



## Current Development Status



VisualIQGenerator is an active academic development project.



Although its main generation, solving, validation, and rendering components have been implemented, the project still requires further work before it can be considered complete.



Areas that may require additional development include:



- Expanding and refining question-generation rules.

- Improving difficulty calibration.

- Increasing test coverage and handling additional edge cases.

- Reviewing the consistency of generated questions and answer options.

- Improving the student and teacher interfaces.

- Refining result management and reporting.

- Improving documentation and technical explanations.

- Conducting broader evaluation of generated questions.



These are development goals, not claims that all features are already available.



## Future Development



Potential future directions include:



- Additional visual reasoning categories.

- More complex matrix-generation algorithms.

- Configurable rule combinations.

- More advanced question validation.

- Improved teacher-oriented functionality.

- Student performance analysis.

- Better question customization and difficulty control.

- Additional integration and end-to-end testing.



## Academic Context



This repository contains work developed for an undergraduate Computer Engineering capstone project.



The project is being developed incrementally, and its implementation and documentation are subject to change as development progresses.



The purpose of publishing the repository is to maintain a transparent development history, improve the software through testing and code review, and explore opportunities for responsible AI-assisted development.



## Contributing



The project is currently under active development.



Suggestions, bug reports, and constructive feedback are welcome. Contributions should preserve the project's core principle: questions must be generated through explicit, verifiable rules rather than retrieved from a static question bank.



## License



This project is licensed under the MIT License.



See the [LICENSE](LICENSE) file for details.



## Author



**Sophia Delkash**



Computer Engineering Student



[GitHub](https://github.com/sophiedlk)


