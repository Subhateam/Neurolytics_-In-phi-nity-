import numpy as np
import pickle

class StateDiscretizer:
    def __init__(self, state_low, state_high, bins=10):
        self.bins = bins
        self.state_low = np.array(state_low, dtype=np.float32)
        self.state_high = np.array(state_high, dtype=np.float32)
        self.bin_width = (self.state_high - self.state_low) / bins

    def discretize(self, state):
        state = np.array(state, dtype=np.float32)
        ratios = (state - self.state_low) / self.bin_width
        new_state = np.floor(ratios).astype(int)
        new_state = np.clip(new_state, 0, self.bins - 1)
        return tuple(new_state)


class QAgent:
    def __init__(self, state_size, action_size, discretizer, learning_rate=0.1, discount_factor=0.99, epsilon=0.1):
        self.state_size = state_size
        self.action_size = int(action_size)  # Ensure it's an int, not numpy.int64
        self.discretizer = discretizer
        self.lr = learning_rate
        self.gamma = discount_factor
        self.epsilon = epsilon

        self.q_table = np.zeros((discretizer.bins,) * state_size + (self.action_size,))

    def act(self, state):
        if np.random.rand() < self.epsilon:
            return np.random.randint(self.action_size)
        discrete_state = self.discretizer.discretize(state)
        return np.argmax(self.q_table[discrete_state])

    def learn(self, state, action, reward, next_state):
        discrete_state = self.discretizer.discretize(state)
        discrete_next_state = self.discretizer.discretize(next_state)

        best_next_action = np.argmax(self.q_table[discrete_next_state])
        td_target = reward + self.gamma * self.q_table[discrete_next_state + (best_next_action,)]
        td_error = td_target - self.q_table[discrete_state + (action,)]
        self.q_table[discrete_state + (action,)] += self.lr * td_error

    def save(self, filename):
        with open(filename, "wb") as f:
            pickle.dump(self.q_table, f)

    def load(self, filename):
        with open(filename, "rb") as f:
            self.q_table = pickle.load(f)
