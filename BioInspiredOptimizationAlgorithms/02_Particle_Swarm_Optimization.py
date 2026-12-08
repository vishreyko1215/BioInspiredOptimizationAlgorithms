
import random

# Fitness function: maximize -(x-3)^2 + 10
def fitness(x):
    return -(x - 3) ** 2 + 10


# Particle Swarm Optimization
def pso():

    particles = [random.uniform(-10, 10) for _ in range(10)]

    velocities = [random.uniform(-1, 1) for _ in range(10)]

    personal_best = particles.copy()

    global_best = max(personal_best, key=fitness)

    w = 0.5
    c1 = 1.5
    c2 = 1.5

    for iteration in range(50):

        for i in range(len(particles)):

            r1 = random.random()
            r2 = random.random()

            # Update velocity
            velocities[i] = (
                w * velocities[i]
                + c1 * r1 * (personal_best[i] - particles[i])
                + c2 * r2 * (global_best - particles[i])
            )

            # Update position
            particles[i] += velocities[i]

            # Update personal best
            if fitness(particles[i]) > fitness(personal_best[i]):
                personal_best[i] = particles[i]

            # Update global best
            if fitness(personal_best[i]) > fitness(global_best):
                global_best = personal_best[i]

    print("Best Position:", global_best)
    print("Best Fitness:", fitness(global_best))


# Run the algorithm
pso()
