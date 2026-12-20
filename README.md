# DALAKIT---ROUTE---FINDER
DALAKIT ROUTE FINDER
A Graph-Based Route Finding Application Using BFS and DFS

Project Description
The Dalakit Route Finder is a Python console application that helps users find possible routes between different locations and streets in Barangay Dalakit, Catarman, Northern Samar.

The project uses a Graph Data Structure to represent the connections between places. It also uses two pathfinding algorithms: Breadth-First Search (BFS) and Depth-First Search (DFS).

The purpose of this project is to demonstrate how graphs and searching algorithms can be used to find routes between connected locations.

Note: This is an educational route-finding application. The roads and connections are modeled for programming purposes and are not verified real-world navigation data.

Municipality Modeled
Barangay: Dalakit
Municipality: Catarman
Province: Northern Samar
Country: Philippines

The program includes important locations and streets within the modeled area, such as:
• Dalakit Barangay Hall
• Dalakit Barangay Council
• Northern Samar Provincial Capitol
• Dalakit Barangay Health Station
• Generoso R. Frigillana Memorial School
• National Irrigation Administration
• DSWD Northern Samar
• Catarman National High School
• Justice Building
• Catarman Airport Terminal
• Capitol Road
• Frigillana Street
• Justice Road
• Other connected streets

Graph Representation
The project uses an Undirected and Unweighted Graph.
The graph is stored using an Adjacency List, which is implemented through a Python dictionary.

What is a Graph?
A graph is a data structure consisting of nodes (vertices) and edges (connections).

In this project:
• Nodes (Vertices): Represent the different locations and streets.
• Edges: Represent the connections between locations and streets.




Example of the Graph

Dalakit Barangay Hall
          |
     Capitol Road
          |
    Frigillana Street
          |
      Justice Road

This is only a simplified illustration of selected connections in the actual graph.

Adjacency List Example
GRAPH = {
    "Dalakit Barangay Hall": ["Capitol Road"],
    "Dalakit Barangay Council": ["Capitol Road"],
    "Northern Samar Provincial Capitol": ["Capitol Road"],
    "Dalakit Barangay Health Station": ["Capitol Road"]
}

Each dictionary key represents a location, while its list contains the locations directly connected to it.
The program also automatically creates two-way connections. This means that if Location A is connected to Location B, Location B is also connected to Location A.


Algorithms Used
The project implements two graph traversal and pathfinding algorithms.

A. Breadth-First Search (BFS)
Breadth-First Search explores neighboring locations level by level.
It uses a queue to keep track of locations that need to be visited.

Purpose:
• Finds a route with the fewest connections in an unweighted graph.
• Avoids visiting the same location more than once.
• Returns the discovered route from the starting point to the destination.

Example:
Starting Point: Dalakit Barangay Hall
Destination: Dalakit Barangay Health Station

BFS ROUTE FOUND
1. Dalakit Barangay Hall
2. Capitol Road
3. Dalakit Barangay Health Station

Number of connections: 2

B. Depth-First Search (DFS)
Depth-First Search explores one path as far as possible before going back and trying another path.
It uses a stack to manage the locations it needs to explore.

Purpose:
• Finds a possible route between two connected locations.
• Explores paths deeply before backtracking.
• Avoids visiting the same location more than once.

Unlike BFS, DFS does not guarantee the route with the fewest connections.

Example:
Starting Point: Dalakit Barangay Hall
Destination: Dalakit Barangay Health Station

DFS ROUTE FOUND
1. Dalakit Barangay Hall
2. Capitol Road
3. Dalakit Barangay Health Station

Number of connections: 2

The actual DFS route may differ depending on the order of connections in the graph.




Features of the Application
The Dalakit Route Finder includes the following features:
Location Selection – Users can enter a location by typing its complete name or selecting its corresponding number.
Input Validation – Checks whether the entered starting point and destination exist in the graph.
Graph Validation – Checks whether all connections exist and are two-way.
BFS Pathfinding – Finds a route with the fewest connections.
DFS Pathfinding – Finds a possible route using depth-first exploration.
Route Display – Displays the locations included in the discovered route.
Connection Counter – Displays the total number of connections in the route.
No-Route Testing – Tests whether the program correctly identifies disconnected locations.
Repeat Search – Allows users to search for another route without restarting the application.

Requirements
Before running the program, make sure you have:
• Python 3 installed on your computer.
• A code editor or terminal.
• No additional Python packages are required because the program uses built-in Python modules.





How to Run the Program
Follow these steps:
Step 1: Download or Clone the Repository
Clone the GitHub repository using:
git clone YOUR_GITHUB_REPOSITORY_URL

Step 2: Open the Project Folder
cd Dalakit-Route-Finder

Step 3: Run the Python Application
python main.py

If your computer uses python3, run:
python3 main.py

Step 4: Select Your Starting Point and Destination
Enter the complete location name or its corresponding number.

Step 5: Choose the Pathfinding Algorithm
Enter 1 to use BFS.
Enter 2 to use DFS.

Step 6: View the Route
The program will display the discovered route and the number of connections.
You can also choose to search for another route.
Sample Program Outputs
Example 1: Successful BFS Search
Starting point: Dalakit Barangay Hall
Destination: Dalakit Barangay Health Station

SELECT PATHFINDING ALGORITHM
1. BFS - Route with the fewest connections
2. DFS - Finds a possible route

Your choice: 1

==============================================================
BFS ROUTE FOUND
1. Dalakit Barangay Hall
2. Capitol Road
3. Dalakit Barangay Health Station

Number of connections: 2
==============================================================

Example 2: Successful DFS Search
Starting point: Dalakit Barangay Hall
Destination: Dalakit Barangay Health Station

SELECT PATHFINDING ALGORITHM
1. BFS - Route with the fewest connections
2. DFS - Finds a possible route

Your choice: 2

==============================================================
DFS ROUTE FOUND
1. Dalakit Barangay Hall
2. Capitol Road
3. Dalakit Barangay Health Station

Number of connections: 2
==============================================================

Example 3: No-Route Test
The program includes a test that creates a copy of the original graph and disconnects Dalakit Barangay Hall from all other locations.
It then checks whether BFS can still find a route to Dalakit Barangay Health Station.

Expected output when the application exits:
NO-ROUTE TEST: PASSED

Thank you for using Dalakit Route Finder!

The test passes when the algorithm correctly determines that no route exists.

Project Structure
Dalakit-Route-Finder/
│
├── main.py
├── README.md
└── CONTRIBUTIONS.md

File descriptions:
main.py – Contains the complete Python source code, graph data, BFS, DFS, and main application.
README.md – Contains the project description, instructions, algorithms, and sample outputs.
CONTRIBUTIONS.md – Records the contributions of each team member.

Team Contributions
The contributions of each team member are documented in the CONTRIBUTIONS.md file.
Each member's actual tasks and responsibilities should be listed to recognize their participation in the project.

Conclusion
The Dalakit Route Finder demonstrates how graph data structures and searching algorithms can be applied to a simple route-finding problem.

Through the implementation of BFS and DFS, the application can search for routes between connected locations. It also demonstrates graph validation, input validation, and no-route testing.

This project helps students understand the practical application of graphs, queues, stacks, and graph traversal algorithms using Python.

Project: Dalakit Route Finder
Technology Used: Python 3
Data Structure: Undirected and Unweighted Graph (Adjacency List)
Algorithms: Breadth-First Search (BFS) and Depth-First Search (DFS)
Location Modeled: Barangay Dalakit, Catarman, Northern Samar, Philippines


A Python-based route finder that uses Graph, Breadth-First Search (BFS), and Depth-First Search (DFS) to find possible routes between places and streets in Barangay Dalakit, Catarman, Northern Samar.
