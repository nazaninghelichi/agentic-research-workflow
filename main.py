from dotenv import load_dotenv
from aisuite import Client
from agents.executor import executor_agent

load_dotenv()

CLIENT = Client()

if __name__ == "__main__":
    topic = "The ensemble Kalman filter for time series forecasting"
    history = executor_agent(topic, CLIENT)

    final_report = history[-1][-1].strip("`")
    print("\n\nFINAL REPORT\n")
    print(final_report)
