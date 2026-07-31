# 🧬 Optimization of Gym-Based Physical Activity Selection for Improved Body Mass Index (BMI)

> A Genetic Algorithm (GA) implementation in Python that optimizes gym workout plans to achieve a healthier Body Mass Index (BMI).

![Python](https://img.shields.io/badge/Python-3.x-blue)
![Optimization](https://img.shields.io/badge/Optimization-Genetic%20Algorithm-green)
![License](https://img.shields.io/badge/License-MIT-yellow)

---

# 📖 Table of Contents

# 📖 Table of Contents

- [Overview](#-overview)
- [Objectives](#-objectives)
- [Genetic Algorithm Workflow](#-genetic-algorithm-workflow)
- [Chromosome Representation](#-chromosome-representation)
- [Exercise Encoding](#-exercise-encoding)
- [Intensity Encoding](#-intensity-encoding)
- [Fitness Function](#-fitness-function)
- [BMI Prediction Model](#-bmi-prediction-model)
- [Genetic Algorithm Components](#-genetic-algorithm-components)
  - [Initialization](#initialization)
  - [Fitness Evaluation](#fitness-evaluation)
  - [Selection](#selection)
  - [Crossover](#crossover)
  - [Mutation](#mutation)
  - [Termination](#termination)
- [Experimental Settings](#-experimental-settings)
- [Experimental Results](#-experimental-results)
  - [Fitness Convergence](#fitness-convergence)
  - [Best Configuration](#-best-configuration)
- [Discussion](#-discussion)
- [Dataset](#-dataset)
- [Project Structure](#-project-structure)
- [Installation](#-installation)
- [Output](#-output)
- [Technologies Used](#-technologies-used)
- [Academic Context](#-academic-context)
- [Disclaimer](#-disclaimer)
- [Acknowledgements](#-acknowledgements)
- [License](#-license)
- [Author](#-author)

---

## 📖 Overview

This project was developed as an individual assignment for **ISP611: Optimization Algorithms and Applications** at **Universiti Teknologi MARA (UiTM)**.

The objective is to apply a **Genetic Algorithm (GA)** to search for an optimal combination of gym exercises that minimizes the difference between a person's predicted BMI and a target healthy BMI.

Instead of manually designing workout routines, the algorithm evolves candidate workout plans through generations using evolutionary operators such as:

- Selection
- Crossover
- Mutation

The best solution represents a workout plan that achieves the highest fitness score while satisfying workout duration and intensity constraints.

---

## 🎯 Objectives

- Implement a Genetic Algorithm from scratch in Python.
- Optimize workout plans for BMI improvement.
- Compare different GA parameter settings.
- Analyze the influence of population size, crossover rate, mutation rate, and generations.

---

## 🧬 Genetic Algorithm Workflow

```
Initialize Population
        │
        ▼
 Evaluate Fitness
        │
        ▼
 Tournament Selection
        │
        ▼
 Single-Point Crossover
        │
        ▼
 Mutation
        │
        ▼
 New Population
        │
        ▼
 Repeat Until Maximum Generation
```

---

# 🧩 Chromosome Representation

Each chromosome represents **one workout plan** consisting of **three exercise sessions**.

```
[E1, D1, I1,
 E2, D2, I2,
 E3, D3, I3]
```

Where:

- **E** = Exercise Type
- **D** = Duration (minutes)
- **I** = Intensity

---

## 🏋️ Exercise Encoding

| Code | Exercise |
|------|-----------|
|1|Treadmill|
|2|Cycling|
|3|Rowing|
|4|Weightlifting|
|5|Jump Rope|

---

## 🔥 Intensity Encoding

| Code | Intensity |
|------|------------|
|1|Low|
|2|Medium|
|3|High|

---

# ⚙️ Fitness Function

The objective minimizes:

- Difference between predicted BMI and target BMI
- Workout duration penalty
- Exercise intensity penalty

Objective function:

```
Objective =
w1 × BMI Difference
+ w2 × Duration Penalty
+ w3 × Intensity Penalty
```

Fitness:

```
Fitness = 1 / (1 + Objective)
```

Weights used:

```
w1 = 0.7
w2 = 0.2
w3 = 0.1
```

---

# 📊 BMI Prediction Model

The BMI prediction is estimated using a simplified heuristic model based on:

- Workout duration
- Exercise intensity
- Estimated calorie expenditure

The predicted BMI is calculated as:

```
BMI Reduction =
(Total Calories × 0.0004)
+
(Total Duration × 0.01)

Predicted BMI =
Current BMI − BMI Reduction
```

> **Note:** This is a simplified educational model for demonstrating optimization techniques and **is not intended for medical or clinical use**.

---

# 🧠 Genetic Algorithm Components

## Initialization

Randomly generates workout plans.

Each chromosome contains:

- 3 exercises
- Random duration (10–60 minutes)
- Random intensity (Low–High)

---

## Fitness Evaluation

Evaluates each workout plan according to:

- BMI difference
- Duration penalty
- Intensity penalty

---

## Selection

Tournament Selection

- Randomly selects 3 chromosomes
- Chooses the chromosome with the highest fitness

---

## Crossover

Block-based Single Point Crossover

The crossover point occurs between workout sessions to preserve exercise structures.

---

## Mutation

Randomly mutates:

- Exercise type
- Duration
- Intensity

Mutation prevents premature convergence and maintains diversity.

---

## Termination

The algorithm stops after reaching the predefined number of generations.

---

# 🧪 Experimental Settings

Three Genetic Algorithm configurations were evaluated.

| Population | Crossover Rate | Mutation Rate | Generations |
|------------:|---------------:|--------------:|------------:|
| 20 | 0.60 | 0.01 | 30 |
| 50 | 0.70 | 0.02 | 30 |
| 100 | 0.80 | 0.05 | 50 |

---

# 📈 Experimental Results

The Genetic Algorithm successfully generated optimized workout plans for all three parameter configurations. The results indicate that increasing the population size, crossover rate, mutation rate, and number of generations generally improved optimization performance.

| Population | Crossover | Mutation | Generations | Best Fitness | Optimized BMI | BMI Reduction |
|------------:|----------:|---------:|------------:|-------------:|--------------:|--------------:|
| 20 | 0.60 | 0.01 | 30 | **0.200510** | **27.696126** | **2.503874** |
| 50 | 0.70 | 0.02 | 30 | **0.203468** | **27.592526** | **2.607474** |
| 100 | 0.80 | 0.05 | 50 | **0.205199** | **27.533326** | **2.666674** |

---

## Fitness Convergence

### Population = 20

![Population 20](ga_results/convergence_pop20_cx0.6_mut0.01_gen30.png)

### Population = 50

![Population 50](ga_results/convergence_pop50_cx0.7_mut0.02_gen30.png)

### Population = 100

![Population 100](ga_results/convergence_pop100_cx0.8_mut0.05_gen50.png)

## 🏆 Best Configuration

The best-performing Genetic Algorithm configuration was:

| Parameter | Value |
|-----------|------:|
| Population Size | **100** |
| Crossover Rate | **0.80** |
| Mutation Rate | **0.05** |
| Generations | **50** |

Performance achieved:

- **Best Fitness:** 0.205199
- **Original BMI:** 30.20
- **Optimized BMI:** 27.533326
- **BMI Reduction:** 2.666674

The optimized workout plan was:

| Exercise | Duration | Intensity |
|----------|---------:|-----------|
| Jump Rope | 60 minutes | High |
| Treadmill | 60 minutes | High |
| Cycling | 60 minutes | High |

---

## 📊 Discussion

The experimental results show a clear improvement in solution quality as the Genetic Algorithm parameters were increased. The configuration with a population size of **100**, crossover rate of **0.80**, mutation rate of **0.05**, and **50 generations** achieved the highest fitness value (**0.205199**) and the greatest BMI reduction (**2.666674**).

Compared with the smaller populations (20 and 50), the larger population provided greater genetic diversity, allowing the algorithm to explore a wider search space and discover better workout combinations. Increasing the crossover and mutation rates also helped maintain diversity and reduced the likelihood of premature convergence. Furthermore, running the algorithm for more generations enabled additional refinement of candidate solutions.

The best workout plan consisted of three high-intensity exercises—Jump Rope, Treadmill, and Cycling—performed for 60 minutes each. This combination maximized the estimated calorie expenditure in the simplified BMI prediction model, resulting in the lowest predicted BMI among all experiments.

# 📂 Dataset

Dataset:

**Gym Members Exercise Dataset**

Kaggle:

https://www.kaggle.com/datasets/valakhorasani/gym-members-exercise-dataset

The dataset contains attributes such as:

- Age
- Gender
- Weight
- Height
- BMI
- Workout Type
- Session Duration
- Calories Burned
- Heart Rate
- Water Intake

---

# 📁 Project Structure

```
gym-bmi-optimization-ga/
│
├── gym_bmi_optimization.py
├── requirements.txt
├── LICENSE
├── gym_members_exercise_tracking.csv
├── ga_results/
│   ├── convergence_pop20_cx0.6_mut0.01_gen30.png
│   ├── convergence_pop50_cx0.7_mut0.02_gen30.png
│   ├── convergence_pop100_cx0.8_mut0.05_gen50.png
│   └── experiment_results.csv
└── README.md
```

---

# 🚀 Installation

Clone the repository

```bash
git clone https://github.com/RinaSyazana/gym-bmi-optimization-ga.git
```

Move into the project

```bash
cd gym-bmi-optimization-ga
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run

```bash
python gym_bmi_optimization.py
```

---

# 📷 Output

The program displays:

- Best workout plan
- Optimized BMI
- BMI reduction
- Fitness convergence graph
- Final comparison table

---

# 🛠 Technologies Used

- Python
- Pandas
- Matplotlib
- Genetic Algorithm

---

# 📚 Academic Context

**Course**

ISP611 – Optimization Algorithms and Applications

Faculty of Computer and Mathematical Sciences

Universiti Teknologi MARA (UiTM)

---

# ⚠ Disclaimer

This project was developed for academic purposes.

The BMI prediction model used in this project is a simplified heuristic designed to demonstrate Genetic Algorithm optimization. It should **not** be interpreted as medical, healthcare, or fitness advice.

---

# 🙏 Acknowledgements

Dataset:

Valakhorasani

Gym Members Exercise Dataset

https://www.kaggle.com/datasets/valakhorasani/gym-members-exercise-dataset

---

# 📄 License

This project is released under the MIT License.

---

## 👩‍💻 Author

**Rina Syazana**

GitHub: https://github.com/RinaSyazana

Bachelor of Information Systems (Hons.) Intelligent Systems Engineering

Universiti Teknologi MARA (UiTM)