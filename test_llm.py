from utils.data_loader import load_data
from utils.preprocessing import DataProcessor
from utils.features import engineer_features

from tools.tool_registry import ToolRegistry
from agents.planner_agent import PlannerAgent

from llm.report_generator import ReportGenerator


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

report = ReportGenerator()

question = (
    "Which buildings are least efficient "
    "and summarise the findings?"
)

planner_output = planner.run(question)

answer = report.generate(
    question,
    planner_output
)

print(answer)