
import random
import math

# Fitness function: minimize (x - 3)^2
def fitness(x):
    return (x - 3) ** 2


# Generate a Levy flight step
def levy_flight():
    u = random.gauss(0, 1)
    v = random.gauss(0, 1)

    step = u / (abs(v) ** (1 / 3) + 0.0001)

    return step


# Cuckoo Search algorithm
def cuckoo_search():

    num_nests = 10
    max_iterations = 50
    discovery_probability = 0.25

    # Initialize nests
    nests = [random.uniform(-10, 10) for _ in range(num_nests)]

    for iteration in range(max_iterations):

        for i in range(num_nests):

            # Generate a new solution using Levy flight
            new_nest = nests[i] + levy_flight()

            # Keep solution within limits
            new_nest = max(-10, min(10, new_nest))

            # Select a random nest
            j = random.randint(0, num_nests - 1)

            # Replace nest if the new solution is better
            if fitness(new_nest) < fitness(nests[j]):
                nests[j] = new_nest

        # Abandon some nests
        for i in range(num_nests):

            if random.random() < discovery_probability:
                nests[i] = random.uniform(-10, 10)

    # Find the best nest
    best_nest = min(nests, key=fitness)

    print("Best Solution:", best_nest)
    print("Best Fitness:", fitness(best_nest))


# Run the algorithm
cuckoo_search()
