import sys
from pydantic import ValidationError
from src.graph_gen import Graph
from src.new_dijkstra import Dijkstra
from typing import TYPE_CHECKING
from src.config_parsing import ParseError, HubData, ConnData
from src import (Parser,
                 HubsFactory,
                 ConnectionsFactory,
                 DronesFactory,
                 RenderMap)
from src.validation import Validator
from src.simulation import Simulation
if TYPE_CHECKING:
    from src import Drone, Hub, Connection


def parse_all(file_name: str) -> tuple[int,
                                       tuple[HubData, ...],
                                       tuple[ConnData, ...]]:
    drones, raw_hubs, raw_conn = Parser.file_opener(file_name)
    clean_drones = Parser.parse_drones(drones[0], drones[1])
    clean_hubs = Parser.parse_hubs(raw_hubs)
    hub_names: set[str] = set()
    for hub in clean_hubs:
        hub_names.add(hub[1])
    clean_conn = Parser.parse_connections(raw_conn, hub_names)
    return clean_drones, clean_hubs, clean_conn


def run_factory(
        parsed_drones: int,
        parsed_hubs: tuple[HubData, ...],
        parsed_conns: tuple[ConnData, ...]
        ) -> tuple[list["Drone"], list["Hub"], list["Connection"]]:
    produced_drones = DronesFactory().make_drones(parsed_drones)
    produced_hubs = HubsFactory().make_hubs(parsed_hubs, parsed_drones)
    produced_conn = ConnectionsFactory().make_connections(parsed_conns)
    return produced_drones, produced_hubs, produced_conn


def validation(parsed_hub: tuple[HubData, ...]) -> None:
    hubs_validator = Validator(parsed_hub)
    hubs_validator.is_unique()
    hubs_validator.unique_zone()


if __name__ == "__main__":
    file_name = "./maps/easy/02_simple_fork.txt"
    try:
        # parsing map text file
        parsed_drone, parsed_hub, parsed_conn = parse_all(file_name)
        validation(parsed_hub)

        # make list of objects for each objects
        drones_list, hubs_list, conns_list = run_factory(parsed_drone,
                                                         parsed_hub,
                                                         parsed_conn)

        # create graph map based on the coordination of each hubs
        new_graph = Graph(hubs_list, conns_list)

        # Find the shortest path from the graph map
        D = Dijkstra(new_graph)
        shortest = D.shortest_distances(set())
        
        # Find the most optimized moves for drone to get to the goal
        drone_sim = Simulation(new_graph, drones_list, shortest)
        drone_sim.run()

        # display rendering through pygame
        # display_map = RenderMap(hubs_list, conns_list)
        # display_map.render_map()

        # TEST
        path_list = D.new_paths()
        for path in path_list:
            print(path)
    except (ParseError, ValidationError, ValueError) as e:
        print(f"[Error] {e}", file=sys.stderr)
        sys.exit(1)
