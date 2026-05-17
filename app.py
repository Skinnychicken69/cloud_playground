print("=====================================")
print("       Cloud Playground Active       ")
print("=====================================")

name = input("Enter your username:")
print(f"welcome to the grid, {name}!")

#this is a quick cloud calculation
servers = 5
containers_per_servers = 4
total_containers = servers + containers_per_servers

print(f"The cloud infrastructure is running {total_containers} total containers curently.")

