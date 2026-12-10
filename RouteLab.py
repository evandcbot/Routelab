import math
import matplotlib.pyplot as plt
from itertools import permutations
import random
import time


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
def greedy(cities):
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

    return bestRoute, bestDistance


def reverseSection(route, i, j):
    reversedRoute = route[:i]
    reversedRoute.extend(route[i:j+1][::-1])
    reversedRoute.extend(route[j+1:])
    return reversedRoute
'switches two nearest paths to see if they are closer, ex. X to ▢'
def twoOpt(route):
    bestRoute = route.copy()
    bestDistance = routeLength(bestRoute)

    improved = True

    while improved:
        improved = False

        for i in range(1, len(route) - 1):
            for j in range(i + 1, len(route)):
                candidateRoute = reverseSection(bestRoute, i, j)
                candidateDistance = routeLength(candidateRoute)
                if candidateDistance < bestDistance:
                    bestRoute = candidateRoute
                    bestDistance = candidateDistance
                    improved = True
    return bestRoute, bestDistance

def visualizeRoute(route, algorithmName):
    x = []
    y = []


    
    for city in route:
        x.append(city[0])
        y.append(city[1])
    x.append(route[0][0])
    y.append(route[0][1])
    plt.plot(x, y, marker="o")
    plt.title(f"RouteLab - {algorithmName}")
    plt.xlabel("X Coordinate")
    plt.ylabel("Y Coordinate")
    plt.grid(True)
    plt.axis("equal")
    plt.figure()


def generateCities(numCities):
    cities = set()
    while len(cities) < numCities:
        xCoord = random.randint(0,100)
        yCoord = random.randint(0,100)
        cities.add((xCoord, yCoord))
    return list(cities)

def benchmarkAlgorithm(algorithm, cities):
    startTime = time.perf_counter()
    bestRoute, bestDistance = algorithm(cities)
    endTime = time.perf_counter()
    elapsedTime = endTime - startTime
    return(bestRoute, bestDistance, elapsedTime)



        
cities = generateCities(10)

gRoute, gDistance, gTime = benchmarkAlgorithm(greedy, cities)
brRoute, bfDis, bfTime = benchmarkAlgorithm(bruteForce, cities)
twoOptRoute, twoOptDistance, twoOptTime = benchmarkAlgorithm(twoOpt, cities)

print(f"Greedy: {gDistance:.2f} units | {gTime:.6f} seconds")
print(f"Brute Force: {bfDis:.2f} units | {bfTime:.6f} seconds")
print(f"twoOpt: {twoOptDistance:.2f} units | {twoOptTime:.6f} seconds")

visualizeRoute(gRoute, "Greedy")
visualizeRoute(brRoute, "Brute Force")
visualizeRoute(twoOptRoute, "2-Opt")
plt.show()

