
import random

# Fitness function: maximize -(x - 3)^2 + 10
def fitness(x):
    return -(x - 3) ** 2 + 10


# Create a 5x5 cellular grid
def create_grid(rows, cols):
    return [
        [random.uniform(-10, 10) for j in range(cols)]
        for i in range(rows)
    ]


# Get neighbouring cells
def get_neighbours(grid, i, j, rows, cols):

    neighbours = [grid[i][j]]

    if i > 0:
        neighbours.append(grid[i - 1][j])

    if i < rows - 1:
        neighbours.append(grid[i + 1][j])

    if j > 0:
        neighbours.append(grid[i][j - 1])

    if j < cols - 1:
        neighbours.append(grid[i][j + 1])

    return neighbours


# Parallel Cellular Algorithm
def parallel_cellular_algorithm():

    rows = 5
    cols = 5
    iterations = 50

    grid = create_grid(rows, cols)

    for iteration in range(iterations):

        # Create a new grid for simultaneous updates
        new_grid = [[0 for j in range(cols)] for i in range(rows)]

        for i in range(rows):
            for j in range(cols):

                # Find the best solution in neighbourhood
                neighbours = get_neighbours(
                    grid, i, j, rows, cols
                )

                best = max(neighbours, key=fitness)

                # Apply random mutation
                new_value = best + random.uniform(-0.5, 0.5)

                # Keep value within limits
                new_value = max(-10, min(10, new_value))

                new_grid[i][j] = new_value

        # Update the entire grid
        grid = new_grid

    # Find the best solution in the grid
    best_solution = max(
        [value for row in grid for value in row],
        key=fitness
    )

    print("Best Solution:", best_solution)
    print("Best Fitness:", fitness(best_solution))


# Run the algorithm
parallel_cellular_algorithm()
