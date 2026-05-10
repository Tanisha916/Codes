import random
from deap import base, creator, tools, algorithms


# ---------------------------------------
# Evaluation Function
# Objective: Minimize f(x) = x1² + x2² + x3²
# ---------------------------------------
def eval_func(individual):
    fitness = sum(x ** 2 for x in individual)
    return (fitness,)   # Must return tuple


# ---------------------------------------
# Create Fitness and Individual Classes
# ---------------------------------------

# Minimize the fitness value
creator.create("FitnessMin", base.Fitness, weights=(-1.0,))

# Individual represented as a list
creator.create("Individual", list, fitness=creator.FitnessMin)


# ---------------------------------------
# Toolbox Setup
# ---------------------------------------
toolbox = base.Toolbox()

# Random float values between -5 and 5
toolbox.register(
    "attr_float",
    random.uniform,
    -5.0,
    5.0
)

# Create an individual with 3 variables
toolbox.register(
    "individual",
    tools.initRepeat,
    creator.Individual,
    toolbox.attr_float,
    n=3
)

# Create population
toolbox.register(
    "population",
    tools.initRepeat,
    list,
    toolbox.individual
)

# Register genetic operations
toolbox.register("evaluate", eval_func)

# Crossover operation
toolbox.register(
    "mate",
    tools.cxBlend,
    alpha=0.5
)

# Mutation operation
toolbox.register(
    "mutate",
    tools.mutGaussian,
    mu=0,
    sigma=1,
    indpb=0.2
)

# Selection operation
toolbox.register(
    "select",
    tools.selTournament,
    tournsize=3
)


# ---------------------------------------
# Main Genetic Algorithm Program
# ---------------------------------------

# Create initial population
population = toolbox.population(n=50)

# Number of generations
generations = 20

# Evolution process
for gen in range(generations):

    # Generate offspring
    offspring = algorithms.varAnd(
        population,
        toolbox,
        cxpb=0.5,
        mutpb=0.1
    )

    # Evaluate offspring fitness
    fits = toolbox.map(toolbox.evaluate, offspring)

    # Assign fitness values
    for fit, ind in zip(fits, offspring):
        ind.fitness.values = fit

    # Select next generation
    population = toolbox.select(
        offspring,
        k=len(population)
    )

    # Find best individual
    best_ind = tools.selBest(population, k=1)[0]

    # Best fitness value
    best_fitness = best_ind.fitness.values[0]

    # Display generation result
    print(f"\nGeneration {gen + 1}")
    print("Best Individual :", best_ind)
    print("Best Fitness    :", best_fitness)


# ---------------------------------------
# Final Result
# ---------------------------------------

print("\n-----------------------------------")
print("Final Best Solution")
print("-----------------------------------")
print("Best Individual :", best_ind)
print("Best Fitness    :", best_fitness)
