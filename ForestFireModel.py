from mesa import Model
from mesa.space import MultiGrid
from mesa.time import BaseScheduler

from TreeAgent import TreeAgent
from FireFighterAgent import FirefighterAgent
from FireControllerAgent import FireControllerAgent


class ForestFireModel(Model):
    def __init__(self, width=50, height=50, density=0.8, num_firefighters=5, fire_spread_chance=0.4):
        super().__init__()
        self.width = width
        self.height = height
        self.density = density
        self.num_firefighters = num_firefighters
        self.fire_spread_chance = fire_spread_chance
        self.trees_on_fire = 0
        self.trees_burned_out = 0
        self.grid = MultiGrid(width, height, torus=False)
        self.schedule = BaseScheduler(self)
        fire_controller = FireControllerAgent(self.next_id(), self)
        self.schedule.add(fire_controller)

        for x in range(self.width):
            for y in range(self.height):
                if self.random.random() < self.density:
                    tree = TreeAgent(self.next_id(), self)
                    self.grid.place_agent(tree, (x, y))
                    self.schedule.add(tree)

        for i in range(self.num_firefighters):
            pos = (self.random.randrange(self.width), self.random.randrange(self.height))
            firefighter = FirefighterAgent(self.next_id(), self)
            self.grid.place_agent(firefighter, pos)
            self.schedule.add(firefighter)
        trees = [agent for agent in self.schedule.agents if isinstance(agent, TreeAgent)]
        if trees:
            center_coord = (self.width // 2, self.height // 2)
            center_tree = min(trees,
                              key=lambda tree: abs(tree.pos[0] - center_coord[0]) + abs(tree.pos[1] - center_coord[1]))
            if center_tree:
                center_tree.state = "Burning"
                self.trees_on_fire = 1

    def step(self):
        self.schedule.step()
        if self.trees_on_fire == 0:
            self.running = False