from utils.data_loader import load_data
from utils.preprocessing import DataProcessor
from utils.features import engineer_features

from tools.tool_registry import ToolRegistry

from agents.planner_agent import PlannerAgent


train, weather, metadata = load_data()

processor = DataProcessor(
    train,
    weather,
    metadata
)

processor.clean()

df = processor.merge()

df = engineer_features(df)

registry = ToolRegistry(df)

planner = PlannerAgent(registry)


questions = [

    "Give me a summary",

    "Show the least efficient buildings",

    "Show anomalies",

    "Show efficiency and summary",

    "Give me building statistics and anomalies",

    "Which buildings are least efficient and provide a summary of the results?"

]


for q in questions:

    print("="*80)

    print(q)

    result = planner.run(q)

    print(result)