import osmnx
import time

from Functions.Efficiency_Measurement.Memory import evaluate_memory
from Functions.Find_Hospitals import Get_Hospitals
from AlgorithmFunctions.Dijkstra import dijkstra_path
from AlgorithmFunctions.A_star import a_star_path


# We Specify the City's name in a specific format the function understands.
city_in_germany = "Potsdam, Germany"
graph = osmnx.graph_from_place(city_in_germany, network_type='drive') # Downloads the city's street network.

# After we finish downloading, a basic plot graph will display the city's street network, ensuring us that it functions.
osmnx.plot_graph(graph)

# Search for hospitals inside the city
hospitals = osmnx.features_from_place(city_in_germany, tags={'amenity': 'hospital'})

# The Coordinates of the street passing by
# GISMA University, Potsdam Campus. Taken From Google Maps.
start_lat_lng = (52.43489951456902, 13.05477160596583)
# Extracting the closest node to the Coordinates Specified (The Node of the Street)
Starting_Node = osmnx.nearest_nodes(graph, X=start_lat_lng[1], Y=start_lat_lng[0])


# Set all the closest nodes to all the hospitals in the list.
hospitals_projected = hospitals.to_crs(hospitals.estimate_utm_crs())
hospital_centroids = hospitals_projected.centroid.to_crs("EPSG:4326")

hospital_list = Get_Hospitals(hospitals, hospital_centroids, graph)

while True:
    for hospital in hospital_list:
        print(f"{hospital_list.index(hospital)}- {hospital['name']}")


    chosen_hospital = int(input("Hospital: "))
    hospital_node = hospital_list[chosen_hospital]["node_id"]


    start_time = time.perf_counter() # Get the start of processing time.
    djikstra_route = dijkstra_path(graph, Starting_Node, hospital_node)  #
    end_time = time.perf_counter()  # Get the end of processing time.
    dijkstra_execution_time_ms = (end_time - start_time) * 1000 # Calculate the amount of time the function took to process.

    evaluate_memory(dijkstra_path, graph, Starting_Node, hospital_node) # Will print out to the user how much
    # Memory the function has utilised. It's separate from the time calculation section to avoid extra delays.

    start_time = time.perf_counter() # Get the start of processing time.
    astar_route = a_star_path(graph, Starting_Node, hospital_node)  #
    end_time = time.perf_counter()  # Get the end of processing time.
    astar_execution_time_ms = (end_time - start_time) * 1000 # Calculate the amount of time the function took to process.

    evaluate_memory(a_star_path, graph, Starting_Node, hospital_node) # Will print out to the user how much
    # Memory the function has utilised. It's separate from the time calculation section to avoid extra delays.


    print("#"*50)
    print("DIKSTRA Execution time: " + str(dijkstra_execution_time_ms))
    print("ASTAR Execution time: " + str(astar_execution_time_ms))
    print("#" * 50)

    if djikstra_route:
        osmnx.plot_graph_route(graph, djikstra_route)
    else:
        print("No path found with DJIKSTRA.")

    if astar_route:
        osmnx.plot_graph_route(graph, astar_route)
    else:
        print("No path found with ASTAR.")