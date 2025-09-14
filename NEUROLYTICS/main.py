from neuro.data_loader import load_campaign_data
from neuro.preprocessing import preprocess_campaign_data
from neuro.environment import AdEnv
from neuro import trainer

def main():
    print(" Starting Neurolytics RL Ad Optimizer...")

    # Step 1: Load Data
    df = load_campaign_data("data/mock_flipkart_dsp_rich.csv")
    print(f" Loaded dataset with {len(df)} rows")

    # Step 2: Preprocess Data
    df_clean = preprocess_campaign_data(df)
    print(f" Preprocessed dataset with {len(df_clean)} rows")

    # Step 3: Create Environment
    env = AdEnv(df_clean)
    print(" Environment initialized.")

    # Step 4: Run Training
    trainer.run_training(env)

    print("Training completed!")

    # Optional: Quick environment test
    print("\n Running quick post-training environment test...")
    state = env.reset()
    print("Initial State:", state)

    for step in range(5):
        action = 0.8  # Example action (scale bids)
        next_state, reward, done, _ = env.step(action)
        print(f"Step {step} -> Reward: {reward}, Next State: {next_state}")
        if done:
            print("Episode finished.")
            break


if __name__ == "__main__":
    main()
