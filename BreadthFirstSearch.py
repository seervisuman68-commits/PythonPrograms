from collections import deque
def bfs(city_map,start):
   visited=set()
   queue=deque()
   visited.add(start)
   queue.append(start)
   print("location visisted:")

   while queue:
       current_node = queue.popleft()
       print(current_node)

       for neighbor in city_map.get(current_node, []):
           if neighbor not in visited:
               visited.add(neighbor)
               queue.append(neighbor)
city_map={
    "Airport":["Mall","Railway Station"],
    "Mall":["Hospital","College"],
    "Railway Station":["Bus Stand"],
    "Hospital":[],
    "College":[],
    "Bus Stand":[]
}
start_location=input("Enter starting location: ")
bfs(city_map, start_location)