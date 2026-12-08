
import random

# Distance between four cities
distance = [
    [0, 10, 15, 20],
    [10, 0, 35, 25],
    [15, 35, 0, 30],
    [20, 25, 30, 0]
]

# ACO parameters
num_ants = 4
num_iterations = 50
alpha = 1
beta = 2
evaporation = 0.5

num_cities = len(distance)

# Initialize pheromone levels
pheromone = [
    [1 for j in range(num_cities)]
    for i in range(num_cities)
]


# Calculate route distance
def calculate_distance(route):
    total = 0

    for i in range(len(route)):
        current_city = route[i]
        next_city = route[(i + 1) % len(route)]

        total += distance[current_city][next_city]

    return total


# Select the next city
def select_next_city(current, unvisited):
    probabilities = []

    for city in unvisited:
        p = (pheromone[current][city] ** alpha) * (
            (1 / distance[current][city]) ** beta
        )
        probabilities.append(p)

    total = sum(probabilities)
    probabilities = [p / total for p in probabilities]

    return random.choices(unvisited, weights=probabilities)[0]


# Main ACO algorithm
def ant_colony():

    global pheromone

    best_route = None
    best_distance = float("inf")

    for iteration in range(num_iterations):

        all_routes = []

        for ant in range(num_ants):

            start = random.randint(0, num_cities - 1)
            route = [start]
            unvisited = list(range(num_cities))
            unvisited.remove(start)

            while unvisited:
                next_city = select_next_city(
                    route[-1], unvisited
                )
                route.append(next_city)
                unvisited.remove(next_city)

            route_distance = calculate_distance(route)
            all_routes.append((route, route_distance))

            if route_distance < best_distance:
                best_distance = route_distance
                best_route = route

        # Evaporate pheromones
        for i in range(num_cities):
            for j in range(num_cities):
                pheromone[i][j] *= (1 - evaporation)

        # Deposit pheromones
        for route, route_distance in all_routes:
            for i in range(num_cities):
                a = route[i]
                b = route[(i + 1) % num_cities]

                pheromone[a][b] += 1 / route_distance
                pheromone[b][a] += 1 / route_distance

    print("Best Route:", best_route)
    print("Shortest Distance:", best_distance)


# Run the algorithm
ant_colony()
