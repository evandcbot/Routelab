import math
from itertools import permutations

cities = [
    (12, 25),
    (48, 90),
    (70, 14),
    (20, 60),
    (83, 45),
    (52, 78),
    (5, 8),
    (91, 92)
]
'finds distance between two points'
def distance(a,b):
    return math.dist(a,b)
'finds the distance if you go from every city to the next in order of list and go back to start'
def routeLength(route):
    total = 0

    for i in range(len(route) - 1):
        total += distance(route[i], route[i + 1])
    total += distance(route[-1], route[0])

    return total
'starts at start, then goes to nearest, and then next closest, and then next closest, and so on'
def nearestNeighbor(start, cities):
    route = [start]
    unvisited = cities.copy()
    unvisited.remove(start)

    while unvisited:
        currentCity = route[-1]
        closestCity = None
        minDistance = float("inf")

        for city in unvisited:
            if distance(currentCity, city) < minDistance:
                minDistance = distance(currentCity, city)
                closestCity = city

        route.append(closestCity)
        unvisited.remove(closestCity)

    return route

'makes sure a route is valid'
def validateRoute(route, cities):
    if len(route) != len(cities):
        return False

    for city in route:
        if city not in cities:
            return False

        if route.count(city) > 1:
            return False

    return True

'full runs with starting at every city (greedy algorithm)'
def betterNearestNeighbor(cities):
    bestDistance = float("inf")
    bestRoute = []

    for city in cities:
        curRoute = nearestNeighbor(city, cities)
        curDistance = routeLength(curRoute)

        if curDistance < bestDistance:
            bestDistance = curDistance
            bestRoute = curRoute

    return bestRoute, bestDistance

'brute force sort'
def bruteForce(cities):
    start = cities[0]
    remainingCities = cities[1:]

    'debug info'
    routesChecked = 0
    bestRoute = []
    bestDistance = float("inf")

    for arrangement in permutations(remainingCities):
        routesChecked += 1

        curRoute = [start] + list(arrangement)

        curRouteLength = routeLength(curRoute)

        if curRouteLength < bestDistance:
            bestDistance = curRouteLength
            bestRoute = curRoute

    return bestRoute, bestDistance, routesChecked


bestRoute, bestDistance, routesChecked = bruteForce(cities)

print("Brute Force Route:", bestRoute)
print("Brute Force Distance:", bestDistance)
print("Valid Route:", validateRoute(bestRoute, cities))
print("Routes Checked:", routesChecked)

