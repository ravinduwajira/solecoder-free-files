from graphlib import TopologicalSorter

needs = {
    "brew": ["press", "cup"],
    "press": ["grind"],
    "pour milk": ["brew", "warm milk"],
}
print(list(TopologicalSorter(needs).static_order()))
