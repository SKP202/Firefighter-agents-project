from mesa import Agent

class TreeAgent(Agent):
    def __init__(self, unique_id, model):
        super().__init__(unique_id, model)
        self.state = "Healthy"

    def get_color(self):
        if self.state == "Burning":
            return "#9E2A2B"
        elif self.state == "Burned Out":
            return "#444444"
        else:
            return "#386641"