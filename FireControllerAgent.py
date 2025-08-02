from mesa import Agent
from TreeAgent import TreeAgent


class FireControllerAgent(Agent):
    def __init__(self, unique_id, model):
        super().__init__(unique_id, model)

    def step(self):
        burning_trees = [agent for agent in self.model.schedule.agents if
                         isinstance(agent, TreeAgent) and agent.state == "Burning"]
        newly_ignited = []
        for tree in burning_trees:
            for neighbor in self.model.grid.get_neighbors(tree.pos, moore=True):
                if isinstance(neighbor, TreeAgent) and neighbor.state == "Healthy":
                    if self.random.random() < self.model.fire_spread_chance:
                        newly_ignited.append(neighbor)
            tree.state = "Burned Out"
            self.model.trees_burned_out += 1
        for tree in newly_ignited:
            if tree.state == "Healthy":
                tree.state = "Burning"
        self.model.trees_on_fire = len([agent for agent in self.model.schedule.agents if
                                        isinstance(agent, TreeAgent) and agent.state == "Burning"])