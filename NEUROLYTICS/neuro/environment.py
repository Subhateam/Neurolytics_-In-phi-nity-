import numpy as np

class AdEnv:
    def __init__(self, data):
        self.data = data
        self.current_step = 0

        # Example: Define state & action sizes
        self.state_size = 3   # CTR, CPC, Budget Utilization (example)
        self.action_size = 5  # Number of bid levels (example)

        self.state_low = [0.0, 0.0, 0.0]
        self.state_high = [1.0, 10.0, 1.0]

    def reset(self):
        self.current_step = 0
        return self._get_state()

    def step(self, action):
        # Mock reward calculation
        reward = np.random.rand() * (action + 1)
        self.current_step += 1
        done = self.current_step >= len(self.data) - 1
        return self._get_state(), reward, done , {}

    def _get_state(self):
        # Mock state vector
        ctr = np.random.rand()
        cpc = np.random.uniform(0.1, 10)
        budget_util = np.random.rand()
        return np.array([ctr, cpc, budget_util], dtype=np.float32)
