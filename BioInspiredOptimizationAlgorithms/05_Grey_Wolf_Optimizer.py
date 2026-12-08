
import random

# Fitness function: minimize (x - 3)^2
def fitness(x):
    return (x - 3) ** 2


# Grey Wolf Optimizer
def grey_wolf_optimizer():

    num_wolves = 10
    max_iterations = 50

    # Initialize wolf positions
    wolves = [random.uniform(-10, 10) for _ in range(num_wolves)]

    for iteration in range(max_iterations):

        # Sort wolves based on fitness
        wolves.sort(key=fitness)

        # Identify Alpha, Beta and Delta wolves
        alpha = wolves[0]
        beta = wolves[1]
        delta = wolves[2]

        a = 2 - (2 * iteration / max_iterations)

        new_wolves = []

        for wolf in wolves:

            # Calculate position using Alpha
            r1 = random.random()
            r2 = random.random()
            A1 = 2 * a * r1 - a
            C1 = 2 * r2
            D_alpha = abs(C1 * alpha - wolf)
            X1 = alpha - A1 * D_alpha

            # Calculate position using Beta
            r1 = random.random()
            r2 = random.random()
            A2 = 2 * a * r1 - a
            C2 = 2 * r2
            D_beta = abs(C2 * beta - wolf)
            X2 = beta - A2 * D_beta

            # Calculate position using Delta
            r1 = random.random()
            r2 = random.random()
            A3 = 2 * a * r1 - a
            C3 = 2 * r2
            D_delta = abs(C3 * delta - wolf)
            X3 = delta - A3 * D_delta

            # Update wolf position
            new_position = (X1 + X2 + X3) / 3

            # Keep position within limits
            new_position = max(-10, min(10, new_position))

            new_wolves.append(new_position)

        wolves = new_wolves

    # Find the best wolf
    best_wolf = min(wolves, key=fitness)

    print("Best Solution:", best_wolf)
    print("Best Fitness:", fitness(best_wolf))


# Run the algorithm
grey_wolf_optimizer()
