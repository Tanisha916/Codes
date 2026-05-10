import numpy as np


# -----------------------------------
# Objective Function
# f(x) = x^2
# Goal: Minimize the function
# -----------------------------------
def objective_function(x):
    return x ** 2


# -----------------------------------
# Initialize Population
# Generates random antibodies
# -----------------------------------
def initialize_population(size, lower_bound, upper_bound):
    return np.random.uniform(lower_bound, upper_bound, size)


# -----------------------------------
# Clone Selected Antibodies
# -----------------------------------
def clone(antibodies, num_clones):
    return np.repeat(antibodies, num_clones)


# -----------------------------------
# Hypermutation
# Adds random noise to clones
# -----------------------------------
def hypermutate(clones, mutation_rate):
    noise = np.random.normal(0, mutation_rate, clones.shape)
    return clones + noise


# -----------------------------------
# Select Best Antibodies
# Based on minimum fitness value
# -----------------------------------
def select_best(population, num_best):

    # Calculate fitness for each antibody
    fitness = np.array([objective_function(x) for x in population])

    # Sort according to fitness
    sorted_indices = np.argsort(fitness)

    # Return best antibodies
    return population[sorted_indices[:num_best]]


# -----------------------------------
# Clonal Selection Algorithm
# -----------------------------------
def clonal_selection_algorithm(
        pop_size=10,
        generations=20,
        clone_factor=5,
        mutation_rate=0.1,
        lower_bound=-10,
        upper_bound=10):

    # Step 1: Initialize population
    population = initialize_population(
        pop_size,
        lower_bound,
        upper_bound
    )

    # Evolution process
    for gen in range(generations):

        # Evaluate fitness
        fitness = np.array(
            [objective_function(x) for x in population]
        )

        # Step 2: Select best antibodies
        best = select_best(population, pop_size // 2)

        # Step 3: Clone selected antibodies
        clones = clone(best, clone_factor)

        # Step 4: Hypermutation
        mutated_clones = hypermutate(clones, mutation_rate)

        # Step 5: Select best mutated antibodies
        population = select_best(mutated_clones, pop_size)

        # Best solution in current generation
        best_solution = population[
            np.argmin(
                [objective_function(x) for x in population]
            )
        ]

        # Display generation result
        print(
            f"Generation {gen + 1}: "
            f"Best Solution = {best_solution:.5f}, "
            f"Fitness = {objective_function(best_solution):.5f}"
        )

    return best_solution


# -----------------------------------
# Main Program
# -----------------------------------

best = clonal_selection_algorithm()

print("\nFinal Best Solution:", best)
print("Final Fitness Value:", objective_function(best))
