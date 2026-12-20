
from collections import deque
from copy import deepcopy


# ==========================================
# DALAKIT ROUTE FINDER
# Barangay Dalakit, Catarman, Northern Samar
# ==========================================

GRAPH = {
    "Dalakit Barangay Hall": ["Capitol Road"],
    "Dalakit Barangay Council": ["Capitol Road"],
    "Northern Samar Provincial Capitol": ["Capitol Road"],
    "Dalakit Barangay Health Station": ["Capitol Road"],

    "Generoso R. Frigillana Memorial School": ["Frigillana Street"],
    "National Irrigation Administration": ["Frigillana Street"],
    "DSWD Northern Samar": ["Frigillana Street"],

    "Catarman National High School": ["Rizal Street Extension"],
    "Justice Building": ["Justice Road"],
    "Catarman Airport Terminal": ["Catarman Airport Road"],

    "Capitol Road": [
        "Dalakit Barangay Hall",
        "Dalakit Barangay Council",
        "Northern Samar Provincial Capitol",
        "Dalakit Barangay Health Station",
        "Catarman Coastal Boulevard",
        "Frigillana Street",
        "E. B. Moore Street",
        "G. B. Tan Street",
        "Escarial Street",
        "Mendiola Street",
        "Roxas Street",
        "Balete Street",
        "Apolinario Mabini Road",
        "J. P. Rizal Street",
        "Catarman Airport Road"
    ],

    "Justice Road": [
        "Justice Building",
        "J. P. Rizal Street",
        "Apolinario Mabini Road",
        "Balete Street",
        "Roxas Street",
        "Mendiola Street",
        "Escarial Street",
        "G. B. Tan Street",
        "E. B. Moore Street",
        "Frigillana Street"
    ],

    "Catarman Coastal Boulevard": [
        "Capitol Road",
        "Frigillana Street"
    ],

    "Frigillana Street": [
        "Capitol Road",
        "Justice Road",
        "Catarman Coastal Boulevard",
        "Generoso R. Frigillana Memorial School",
        "National Irrigation Administration",
        "DSWD Northern Samar"
    ],

    "J. P. Rizal Street": [
        "Capitol Road",
        "Justice Road"
    ],

    "Apolinario Mabini Road": ["Capitol Road", "Justice Road"],
    "Balete Street": ["Capitol Road", "Justice Road"],
    "Roxas Street": ["Capitol Road", "Justice Road"],
    "Mendiola Street": ["Capitol Road", "Justice Road"],
    "Escarial Street": ["Capitol Road", "Justice Road"],
    "G. B. Tan Street": ["Capitol Road", "Justice Road"],
    "E. B. Moore Street": ["Capitol Road", "Justice Road"],

    "Rizal Street Extension": [
        "Catarman National High School",
        "J. P. Rizal Street"
    ],

    "Catarman Airport Road": [
        "Capitol Road",
        "Catarman Airport Terminal"
    ]
}


# ==========================================
# MAKE GRAPH CONNECTIONS TWO-WAY
# ==========================================

for neighbors in list(GRAPH.values()):
    for neighbor in neighbors:
        GRAPH.setdefault(neighbor, [])

for location, neighbors in list(GRAPH.items()):
    for neighbor in list(neighbors):
        if location not in GRAPH[neighbor]:
            GRAPH[neighbor].append(location)


# ==========================================
# VALIDATE GRAPH
# ==========================================

def validate_graph(graph):
    for location, neighbors in graph.items():
        for neighbor in neighbors:
            if neighbor not in graph:
                raise ValueError(
                    f"{neighbor} is missing from the graph."
                )

            if location not in graph[neighbor]:
                raise ValueError(
                    f"Connection is not two-way: {location} <-> {neighbor}"
                )


# ==========================================
# NORMALIZE LOCATION INPUT
# ==========================================

def normalize_location(user_text, graph):
    cleaned = " ".join(user_text.strip().split()).casefold()

    for location in graph:
        if location.casefold() == cleaned:
            return location

    if cleaned.isdigit():
        index = int(cleaned) - 1
        locations = list(graph.keys())

        if 0 <= index < len(locations):
            return locations[index]

    return None


# ==========================================
# BREADTH-FIRST SEARCH (BFS)
# ==========================================

def breadth_first_search(graph, start, destination):

    queue = deque([[start]])
    visited = {start}

    while queue:
        path = queue.popleft()
        current = path[-1]

        if current == destination:
            return path

        for neighbor in graph[current]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(path + [neighbor])

    return None


# ==========================================
# DEPTH-FIRST SEARCH (DFS)
# ==========================================

def depth_first_search(graph, start, destination):

    stack = [[start]]
    visited = {start}

    while stack:
        path = stack.pop()
        current = path[-1]

        if current == destination:
            return path

        for neighbor in reversed(graph[current]):
            if neighbor not in visited:
                visited.add(neighbor)
                stack.append(path + [neighbor])

    return None


# ==========================================
# DISPLAY AVAILABLE LOCATIONS
# ==========================================

def display_locations(graph):

    print("\nAVAILABLE PLACES AND STREETS IN DALAKIT")
    print("-" * 55)

    for number, location in enumerate(graph, start=1):
        print(f"{number:2}. {location}")

    print("\nEnter a number or the complete place/street name.")


# ==========================================
# GET LOCATION INPUT
# ==========================================

def get_location(prompt, graph):

    while True:
        entered = input(prompt)
        location = normalize_location(entered, graph)

        if location is not None:
            return location

        print("Invalid location. Please choose from the list.")


# ==========================================
# CHOOSE ALGORITHM
# ==========================================

def choose_algorithm():

    while True:
        print("\nSELECT PATHFINDING ALGORITHM")
        print("1. BFS - Route with the fewest connections")
        print("2. DFS - Finds a possible route")

        choice = input("Your choice: ").strip()

        if choice in ("1", "2"):
            return choice

        print("Invalid choice. Please enter 1 or 2.")


# ==========================================
# TEST NO ROUTE
# ==========================================

def run_no_route_test():

    test_graph = deepcopy(GRAPH)

    test_graph["Dalakit Barangay Hall"] = []

    for neighbors in test_graph.values():
        if "Dalakit Barangay Hall" in neighbors:
            neighbors.remove("Dalakit Barangay Hall")

    result = breadth_first_search(
        test_graph,
        "Dalakit Barangay Hall",
        "Dalakit Barangay Health Station"
    )

    return result is None


# ==========================================
# MAIN PROGRAM
# ==========================================

def main():

    validate_graph(GRAPH)

    print("=" * 62)
    print("              DALAKIT ROUTE FINDER")
    print("     Barangay Dalakit, Catarman, Northern Samar")
    print("=" * 62)

    print("Educational route finder using Graph, BFS, and DFS.")
    print("This is not a verified navigation application.")

    while True:

        display_locations(GRAPH)

        start = get_location("\nStarting point: ", GRAPH)
        destination = get_location("Destination: ", GRAPH)

        algorithm = choose_algorithm()

        if algorithm == "1":
            route = breadth_first_search(GRAPH, start, destination)
            algorithm_name = "BFS"
        else:
            route = depth_first_search(GRAPH, start, destination)
            algorithm_name = "DFS"

        print("\n" + "=" * 62)

        if route:
            print(f"{algorithm_name} ROUTE FOUND")

            for number, location in enumerate(route, start=1):
                print(f"{number}. {location}")

            print(f"\nNumber of connections: {len(route) - 1}")

        else:
            print("NO ROUTE FOUND")
            print(f"No connected route from {start} to {destination}.")

        print("=" * 62)

        again = input("\nFind another route? (y/n): ").strip().casefold()

        if again not in ("y", "yes"):
            break

    print("\nNO-ROUTE TEST:",
          "PASSED" if run_no_route_test() else "FAILED")

    print("\nThank you for using Dalakit Route Finder!")


# ==========================================
# RUN PROGRAM
# ==========================================

if __name__ == "__main__":
    main()
