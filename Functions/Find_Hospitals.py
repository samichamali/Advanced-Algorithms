import osmnx


def Get_Hospitals(hospitals, hospital_centroids, graph):
    hospital_list = []
    for index, row in hospitals.iterrows():
        # Grab the Hospital's name from the row
        name = row.get('name')

        # Grab the longitude and latitude from the centroids
        hospitallongitude = hospital_centroids.loc[index].x
        hospitallatitude = hospital_centroids.loc[index].y

        # Find the nearest node on the graph to this hospital
        node_id = osmnx.nearest_nodes(graph, X=hospitallongitude, Y=hospitallatitude)


        hospital_list.append({'name': name, 'node_id': node_id})

    return hospital_list