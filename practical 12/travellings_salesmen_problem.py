
from itertools import permutations

def tsp(distances, cities, start):
    other_cities = [city for city in cities if city != start]

    min_cost = float('inf')
    best_route = []

    for route in permutations(other_cities):
        path = [start] + list(route) + [start]

        cost = 0

        for i in range(len(path) - 1):
            cost += distances[(path[i], path[i + 1])]

        if cost < min_cost:
            min_cost = cost
            best_route = path

    return best_route, min_cost


# Define cities
cities = ['A', 'B', 'C', 'D']

# Define distances between cities
distances = {
    ('A', 'B'): 10, ('B', 'A'): 10,
    ('A', 'C'): 15, ('C', 'A'): 15,
    ('A', 'D'): 20, ('D', 'A'): 20,
    ('B', 'C'): 35, ('C', 'B'): 35,
    ('B', 'D'): 25, ('D', 'B'): 25,
    ('C', 'D'): 30, ('D', 'C'): 30
}

# Starting city
start = 'A'

# Find shortest route
route, cost = tsp(distances, cities, start)

print("Shortest Route:", " -> ".join(route))
print("Minimum Distance:", cost)
