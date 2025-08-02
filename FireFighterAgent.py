from mesa import Agent
from TreeAgent import TreeAgent


class FirefighterAgent(Agent):
    def __init__(self, unique_id, model):
        super().__init__(unique_id, model)
        self.fires_extinguished = 0

    def step(self):
        burning_trees = [agent for agent in self.model.schedule.agents if
                         isinstance(agent, TreeAgent) and agent.state == "Burning"]

        if not burning_trees:
            self.random_move()
            return
        closest_fire = min(burning_trees, key=lambda tree: self.distance_to(tree))
        self.move_towards(closest_fire)
        agents_on_cell = self.model.grid.get_cell_list_contents(self.pos)
        for agent in agents_on_cell:
            if isinstance(agent, TreeAgent) and agent.state == "Burning":
                agent.state = "Burned Out"
                self.fires_extinguished += 1
                self.model.trees_burned_out += 1
                break

    def distance_to(self, other_agent):
        return abs(self.pos[0] - other_agent.pos[0]) + abs(self.pos[1] - other_agent.pos[1])

    def move_towards(self, target_agent):
        dx = target_agent.pos[0] - self.pos[0]
        dy = target_agent.pos[1] - self.pos[1]
        new_x, new_y = self.pos
        if dx > 0:
            new_x += 1
        elif dx < 0:
            new_x -= 1
        if dy > 0:
            new_y += 1
        elif dy < 0:
            new_y -= 1
        if not self.model.grid.out_of_bounds((new_x, new_y)):
            self.model.grid.move_agent(self, (new_x, new_y))

    def random_move(self):
        possible_steps = self.model.grid.get_neighborhood(self.pos, moore=True, include_center=False)
        new_position = self.random.choice(possible_steps)
        if not self.model.grid.out_of_bounds(new_position):
            self.model.grid.move_agent(self, new_position)