import matplotlib.pyplot as plt
import numpy as np
import os

def plot_simulation(results, start_price, ticker):
    os.makedirs("output", exist_ok=True)

    # Create a figure explicitly
    fig, ax = plt.subplots(figsize=(10, 5))
    ax.plot(results, color="skyblue", alpha=0.05)
    ax.set_title(f"{ticker} Monte Carlo Simulation Paths")
    ax.set_xlabel("Days")
    ax.set_ylabel("Price")

    # Save to file
    plt.tight_layout()
    plt.savefig(f"output/{ticker}_simulation.png")
    print(f"Graph saved to output/{ticker}_simulation.png")

    # Return figure for Streamlit
    return fig


def plot_distribution(results):
    os.makedirs("output", exist_ok=True)

    fig, ax = plt.subplots(figsize=(8, 4))
    ax.hist(results[-1], bins=50, color="purple", alpha=0.6)
    ax.set_title("Distribution of Simulated Final Prices")
    ax.set_xlabel("Price")
    ax.set_ylabel("Frequency")

    plt.tight_layout()
    plt.savefig("output/distribution.png")
    print("Distribution graph saved to output/distribution.png")

    return fig
