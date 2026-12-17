def number(bus_stops: list[list[int]]) -> int:
  people_on_bus = 0
  for on, off in bus_stops:
    people_on_bus += on - off
  return people_on_bus


print(number([[10, 0], [3, 5], [5, 8]]))  