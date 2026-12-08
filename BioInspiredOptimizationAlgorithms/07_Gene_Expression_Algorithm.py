
import random

# Fitness function: maximize -(x - 2.5)^2 + 10
def fitness(x):
    return -(x - 2.5) ** 2 + 10


# Decode gene sequence into a numerical value
def decode(chromosome):
    value = int("".join(map(str, chromosome)), 10)
    return (value / 9999) * 5


# Create initial population
def create_population(size):
    return [
        [random.randint(0, 9) for _ in range(4)]
        for _ in range(size)
    ]


# Select an individual using tournament selection
def selection(population):

    a = random.choice(population)
    b = random.choice(population)

    if fitness(decode(a)) > fitness(decode(b)):
        return a

    return b


# Perform crossover
def crossover(parent1, parent2):

    point = random.randint(1, 3)

    child = parent1[:point] + parent2[point:]

    return child


# Perform mutation
def mutation(chromosome):

    for i in range(len(chromosome)):

        if random.random() < 0.1:
            chromosome[i] = random.randint(0, 9)

    return chromosome


# Gene Expression Algorithm
def gene_expression_algorithm():

    population_size = 10
    generations = 50

    population = create_population(population_size)

    for generation in range(generations):

        new_population = []

        # Preserve the best individual
        best = max(
            population,
            key=lambda c: fitness(decode(c))
        )

        new_population.append(best.copy())

        while len(new_population) < population_size:

            parent1 = selection(population)
            parent2 = selection(population)

            child = crossover(parent1, parent2)

            child = mutation(child)

            new_population.append(child)

        population = new_population

    # Find the best chromosome
    best_chromosome = max(
        population,
        key=lambda c: fitness(decode(c))
    )

    best_solution = decode(best_chromosome)

    print("Best Gene Sequence:", best_chromosome)
    print("Best Solution:", best_solution)
    print("Best Fitness:", fitness(best_solution))


# Run the algorithm
gene_expression_algorithm()
