# Simulate biological growth over time


def simulate_growth(initial_population, growth_rate, generations):
    """
    Return the population after each generation using exponential growth.

    Args:
        initial_population (int | float): Starting population.
        growth_rate (float): Fractional growth per generation.
        generations (int): Number of generations to simulate.
    """
    if initial_population < 0:
        raise ValueError("initial_population cannot be negative")
    if growth_rate < -1:
        raise ValueError("growth_rate cannot be less than -1")
    if not isinstance(generations, int) or isinstance(generations, bool):
        raise TypeError("generations must be an integer")
    if generations < 0:
        raise ValueError("generations cannot be negative")

    population = initial_population
    history = [population]
    for _ in range(generations):
        population *= 1 + growth_rate
        history.append(population)
    return history


def run_bio_computational_task(task_name, data):
    """Backward-compatible entry point for earlier versions."""
    from .bio_computing import run_bio_computational_task as run_task

    return run_task(task_name, data)


if __name__ == "__main__":
    print(f"Growth History: {simulate_growth(10, 0.2, 5)}")
