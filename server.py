from mesa.visualization.modules import CanvasGrid, TextElement
from mesa.visualization.ModularVisualization import ModularServer
from mesa.visualization.UserParam import Slider
from ForestFireModel import ForestFireModel
from TreeAgent import TreeAgent
from FireFighterAgent import FirefighterAgent

class StatsDisplay(TextElement):
    def render(self, model):
        on_fire = model.trees_on_fire
        burned_out = model.trees_burned_out
        total_trees = len([a for a in model.schedule.agents if isinstance(a, TreeAgent)])
        return f"Trees on Fire: {on_fire} | Burned Out: {burned_out} / {total_trees}"

def agent_portrayal(agent):
    if isinstance(agent, TreeAgent):
        return {
            "Shape": "rect", "w": 1, "h": 1, "Filled": "true", "Layer": 0,
            "Color": agent.get_color()
        }
    elif isinstance(agent, FirefighterAgent):
        return {
            "Shape": "circle", "r": 0.7, "Filled": "true", "Layer": 1,
            "Color": "blue"
        }
    return {}


grid = CanvasGrid(agent_portrayal, 50, 50, 600, 600)
stats_display = StatsDisplay()

server = ModularServer(
    ForestFireModel,
    [grid, stats_display],
    "Forest Fire Model",
    {
        "density": Slider("Tree Density", 0.8, 0.1, 1.0, 0.05),
        "num_firefighters": Slider("Number of Firefighters", 5, 0, 20, 1),
        "fire_spread_chance": Slider("Fire Spread Chance", 0.4, 0.0, 1.0, 0.05),
        "width": 50,
        "height": 50,
    }
)

server.port = 8521