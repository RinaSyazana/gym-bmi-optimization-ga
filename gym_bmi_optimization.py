import pandas as pd
import random
import matplotlib.pyplot as plt
import os  # Added for folder operations

# =====================================================
# CREATE OUTPUT FOLDER
# =====================================================
output_folder = "ga_results"
if not os.path.exists(output_folder):
    os.makedirs(output_folder)

# =====================================================
# LOAD DATASET
# =====================================================
df = pd.read_csv("gym_members_exercise_tracking.csv")
df = df.dropna()

person = df.iloc[0]

base_weight = person["Weight (kg)"]
base_height = person["Height (m)"]
base_bmi = person["BMI"]

target_bmi = 22

# =====================================================
# FITNESS WEIGHTS
# =====================================================
w1 = 0.7
w2 = 0.2
w3 = 0.1

# =====================================================
# EXERCISE MAPPING
# =====================================================
exercise_map = {
    1: "Treadmill",
    2: "Cycling",
    3: "Rowing",
    4: "Weightlifting",
    5: "Jump Rope"
}

intensity_map = {
    1: "Low",
    2: "Medium",
    3: "High"
}

# =====================================================
# DURATION PENALTY
# =====================================================
def duration_penalty(chromosome):

    total_duration = sum(
        chromosome[i]
        for i in range(1, len(chromosome), 3)
    )

    if total_duration < 60:
        return (60 - total_duration) / 60

    elif total_duration > 180:
        return (total_duration - 180) / 180

    return 0

# =====================================================
# CHROMOSOME CREATION
# =====================================================
def create_chromosome():

    chromosome = []

    for _ in range(3):

        exercise = random.randint(1, 5)
        duration = random.randint(10, 60)
        intensity = random.randint(1, 3)

        chromosome.extend([
            exercise,
            duration,
            intensity
        ])

    return chromosome

# =====================================================
# INTENSITY PENALTY
# =====================================================
def intensity_penalty(chromosome):

    penalty = 0
    cardio = [1, 2, 3, 5]

    for i in range(0, len(chromosome), 3):
        exercise = chromosome[i]
        intensity = chromosome[i + 2]

        if exercise in cardio and intensity == 1:
            penalty += 1

    return penalty

# =====================================================
# INITIAL POPULATION
# =====================================================
def init_population(pop_size):

    return [
        create_chromosome()
        for _ in range(pop_size)
    ]

# =====================================================
# BMI PREDICTION MODEL
# =====================================================
def predict_bmi(chromosome, weight, height):

    bmi = weight / (height ** 2)
    total_duration = 0
    total_calories = 0

    for i in range(0, len(chromosome), 3):
        duration = chromosome[i + 1]
        intensity = chromosome[i + 2]

        total_duration += duration

        calorie_burn = duration * intensity * 4
        total_calories += calorie_burn

    bmi_reduction = (
        total_calories * 0.0004
        + total_duration * 0.01
    )

    predicted_bmi = bmi - bmi_reduction

    return predicted_bmi

# =====================================================
# FITNESS FUNCTION
# =====================================================
def fitness(chromosome):
    predicted_bmi = predict_bmi(
        chromosome,
        base_weight,
        base_height
    )

    bmi_term = abs(
        predicted_bmi - target_bmi
    )

    pd = duration_penalty(chromosome)
    pi = intensity_penalty(chromosome)

    objective = (
        w1 * bmi_term
        + w2 * pd
        + w3 * pi
    )

    return 1 / (1 + objective)

# =====================================================
# SELECTION
# =====================================================
def selection(population):
    tournament = random.sample(
        population,
        3
    )

    tournament.sort(
        key=lambda x: fitness(x),
        reverse=True
    )

    return tournament[0]

# =====================================================
# CROSSOVER
# =====================================================
def crossover(parent1,
              parent2,
              crossover_rate):

    if random.random() > crossover_rate:
        return (
            parent1[:],
            parent2[:]
        )

    point = random.randint(1, 2) * 3

    child1 = (
        parent1[:point]
        + parent2[point:]
    )

    child2 = (
        parent2[:point]
        + parent1[point:]
    )

    return child1, child2

# =====================================================
# MUTATION
# =====================================================
def mutate(chromosome,
           mutation_rate):

    for i in range(len(chromosome)):
        if random.random() < mutation_rate:
            if i % 3 == 0:
                chromosome[i] = random.randint(
                    1,
                    5
                )

            elif i % 3 == 1:
                chromosome[i] = random.randint(
                    10,
                    60
                )

            else:
                chromosome[i] = random.randint(
                    1,
                    3
                )
    return chromosome

# =====================================================
# MAIN GA
# =====================================================
def run_ga(pop_size,
           crossover_rate,
           mutation_rate,
           generations):

    population = init_population(pop_size)

    best_history = []

    for gen in range(generations):

        new_population = []

        for _ in range(pop_size // 2):
            parent1 = selection(population)
            parent2 = selection(population)

            child1, child2 = crossover(
                parent1,
                parent2,
                crossover_rate
            )

            child1 = mutate(
                child1,
                mutation_rate
            )

            child2 = mutate(
                child2,
                mutation_rate
            )

            new_population.extend(
                [child1, child2]
            )

        population = new_population

        best = max(
            population,
            key=fitness
        )

        best_history.append(
            fitness(best)
        )

    return best, best_history

# =====================================================
# EXPERIMENT SETTINGS
# =====================================================
configs = [
    (20, 0.6, 0.01, 30),
    (50, 0.7, 0.02, 30),
    (100, 0.8, 0.05, 50)
]

results = []

# =====================================================
# RUN EXPERIMENTS
# =====================================================
for idx, (pop, cx, mut, gen) in enumerate(configs):

    print("\n====================")
    print(
        f"Population={pop}, "
        f"Crossover={cx}, "
        f"Mutation={mut}, "
        f"Generations={gen}"
    )

    best, history = run_ga(
        pop,
        cx,
        mut,
        gen
    )

    best_bmi = predict_bmi(
        best,
        base_weight,
        base_height
    )

    bmi_reduction = (
        base_bmi - best_bmi
    )

    results.append({
        "Population": pop,
        "Crossover": cx,
        "Mutation": mut,
        "Generations": gen,
        "Best Fitness": fitness(best),
        "Optimized BMI": best_bmi,
        "BMI Reduction": bmi_reduction
    })

    print("\nBest Workout Plan")

    for i in range(0, len(best), 3):

        print(
            exercise_map[best[i]],
            "-",
            best[i+1],
            "minutes",
            "-",
            intensity_map[best[i+2]]
        )

    print(
        "\nOriginal BMI:",
        round(base_bmi, 2)
    )

    print(
        "Optimized BMI:",
        round(best_bmi, 2)
    )

    print(
        "BMI Reduction:",
        round(bmi_reduction, 2)
    )

    # =====================================================
    # PLOT AND SAVE GRAPH
    # =====================================================
    plt.figure(figsize=(10, 6))
    plt.plot(history, linewidth=2, color='blue')
    plt.title(
        f"Fitness Convergence (Pop={pop}, Crossover={cx}, Mutation={mut})"
    )
    plt.xlabel("Generation")
    plt.ylabel("Fitness")
    plt.grid(True, alpha=0.3)
    
    # Save the graph
    filename = f"convergence_pop{pop}_cx{cx}_mut{mut}_gen{gen}.png"
    filepath = os.path.join(output_folder, filename)
    plt.savefig(filepath, dpi=300, bbox_inches='tight')
    print(f"\nGraph saved as: {filepath}")
    
    plt.show()
    plt.close()  # Close the figure to free memory

# =====================================================
# COMPARISON TABLE
# =====================================================
results_df = pd.DataFrame(results)

print("\n====================")
print("FINAL COMPARISON")
print(results_df)

# Save results to CSV
results_csv_path = os.path.join(output_folder, "experiment_results.csv")
results_df.to_csv(results_csv_path, index=False)
print(f"\nResults saved to: {results_csv_path}")