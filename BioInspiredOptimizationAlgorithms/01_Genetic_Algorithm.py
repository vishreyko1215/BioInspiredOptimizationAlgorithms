
import random

# Fitness function: maximize x * (31 - x)
def fitness(x):
    return x * (31 - x)


# Create initial population
def create_population(size):
    return [random.randint(0, 31) for _ in range(size)]


# Select the best individual using tournament selection
def selection(population):
    a = random.choice(population)
    b = random.choice(population)

    if fitness(a) > fitness(b):
        return a
    else:
        return b


# Perform crossover
def crossover(parent1, parent2):
    child = random.choice([parent1, parent2])
    return child


# Perform mutation
def mutation(child):
    if random.random() < 0.1:
        child = random.randint(0, 31)

    return child


# Main Genetic Algorithm
def genetic_algorithm():
    population = create_population(10)

    for generation in range(50):

        new_population = []

        for i in range(len(population)):
            parent1 = selection(population)
            parent2 = selection(population)

            child = crossover(parent1, parent2)
            child = mutation(child)

            new_population.append(child)

        population = new_population

    best = max(population, key=fitness)

    print("Best Solution:", best)
    print("Best Fitness:", fitness(best))


# Run the algorithm
genetic_algorithm()
