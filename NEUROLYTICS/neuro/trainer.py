from neuro.agent import QAgent, StateDiscretizer

def run_training(env, episodes=1000):
    print("Training started...")
    state_size = env.state_size
    action_size = env.action_size
    discretizer = StateDiscretizer(env.state_low, env.state_high, bins=10)
    agent = QAgent(state_size, action_size, discretizer)

    for episode in range(episodes):
        state = env.reset()
        total_reward = 0
        done = False

        while not done:
            action = agent.act(state)
            next_state, reward, done, _ = env.step(action)
            agent.learn(state, action, reward, next_state)
            state = next_state
            total_reward += reward

        print(f"Episode {episode+1}/{episodes} - Total Reward: {total_reward:.2f}")

    agent.save("models/q_agent.pkl")
    print("Training complete. Model saved to models/q_agent.pkl")
