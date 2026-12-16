import random

# Function to minimize
def cost(x):
    return (x - 5) ** 2


# =========================
# 1. SGD
# =========================

x = 10
learning_rate = 0.1

for i in range(100):

    # Gradient of (x - 5)^2 is 2(x - 5)
    gradient = 2 * (x - 5)

    # Move in the opposite direction of gradient
    x = x - learning_rate * gradient

sgd_x = x
sgd_cost = cost(x)


# =========================
# 2. METAHEURISTIC
# Genetic Algorithm
# =========================

# Generate random solutions
population = [random.uniform(0, 10) for _ in range(20)]

for generation in range(100):

    # Sort according to cost
    population.sort(key=cost)

    # Keep the best solutions
    best = population[:5]

    new_population = best.copy()

    while len(new_population) < 20:

        # Select a good solution
        parent = random.choice(best)

        # Make a small random change
        child = parent + random.uniform(-1, 1)

        # Keep within range
        child = max(0, min(10, child))

        new_population.append(child)

    population = new_population

meta_x = min(population, key=cost)
meta_cost = cost(meta_x)


# =========================
# COMPARISON
# =========================

print("----- RESULTS -----")

print("\nSGD:")
print("Best x =", sgd_x)
print("Cost =", sgd_cost)

print("\nMetaheuristic (Genetic Algorithm):")
print("Best x =", meta_x)
print("Cost =", meta_cost)
