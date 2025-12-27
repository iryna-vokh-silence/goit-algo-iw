import random
import math

def sphere_function(x):
    return sum(xi ** 2 for xi in x)

def clamp(value, bounds):
    return max(bounds[0], min(value, bounds[1]))

def get_neighbor(current_solution, bounds, step_size=0.1):
    neighbor = []
    for i, x in enumerate(current_solution):
        new_x = x + random.uniform(-step_size, step_size)
        new_x = clamp(new_x, bounds[i])
        neighbor.append(new_x)
    return neighbor

def hill_climbing(func, bounds, iterations=1000, epsilon=1e-6):
    current_solution = [random.uniform(b[0], b[1]) for b in bounds]
    current_value = func(current_solution)
    
    step_size = 0.1 

    for _ in range(iterations):
        neighbor = get_neighbor(current_solution, bounds, step_size)
        neighbor_value = func(neighbor)

        if neighbor_value < current_value:
            if abs(neighbor_value - current_value) < epsilon:
                current_solution = neighbor
                current_value = neighbor_value
                break
            
            current_solution = neighbor
            current_value = neighbor_value
            
    return current_solution, current_value

def random_local_search(func, bounds, iterations=1000, epsilon=1e-6):
    current_solution = [random.uniform(b[0], b[1]) for b in bounds]
    current_value = func(current_solution)
    
    step_size = 0.2

    for _ in range(iterations):
        candidate = get_neighbor(current_solution, bounds, step_size)
        candidate_value = func(candidate)

        if candidate_value < current_value:
            if abs(candidate_value - current_value) < epsilon:
                current_solution = candidate
                current_value = candidate_value
                break
                
            current_solution = candidate
            current_value = candidate_value

    return current_solution, current_value

def simulated_annealing(func, bounds, iterations=1000, temp=1000, cooling_rate=0.95, epsilon=1e-6):
    current_solution = [random.uniform(b[0], b[1]) for b in bounds]
    current_value = func(current_solution)
    
    best_solution = list(current_solution)
    best_value = current_value
    
    step_size = 0.1

    for _ in range(iterations):
        if temp < epsilon:
            break

        neighbor = get_neighbor(current_solution, bounds, step_size)
        neighbor_value = func(neighbor)
        
        delta = neighbor_value - current_value

        if delta < 0 or random.random() < math.exp(-delta / temp):
            current_solution = neighbor
            current_value = neighbor_value
            
            if current_value < best_value:
                best_solution = list(current_solution)
                best_value = current_value
                
            if abs(delta) < epsilon and delta < 0:
                 break

        temp *= cooling_rate

    return best_solution, best_value

if __name__ == "__main__":
    bounds = [(-5, 5), (-5, 5)]

    print("Hill Climbing:")
    hc_solution, hc_value = hill_climbing(sphere_function, bounds)
    print("Розв'язок:", hc_solution, "Значення:", hc_value)

    print("\nRandom Local Search:")
    rls_solution, rls_value = random_local_search(sphere_function, bounds)
    print("Розв'язок:", rls_solution, "Значення:", rls_value)

    print("\nSimulated Annealing:")
    sa_solution, sa_value = simulated_annealing(sphere_function, bounds)
    print("Розв'язок:", sa_solution, "Значення:", sa_value)