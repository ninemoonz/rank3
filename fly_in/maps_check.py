import sys
import os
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


if __name__ == "__main__":    
	p = r"./maps"

	for e in os.scandir(p):
		if e.is_file():
			with open(e.path, "r") as f:
				print("Content of", e.name, ":")
				print(f.read())
