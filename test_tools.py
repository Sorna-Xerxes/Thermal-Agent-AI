from utils.data_loader import load_data
from utils.preprocessing import DataProcessor
from utils.features import engineer_features

from tools.tool_registry import ToolRegistry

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

print(registry.list_tools())

print()

print(registry.get_tool("metrics").run())

print()

print(registry.get_tool("summary").run())

print()

print(registry.get_tool("efficiency").run()["rows"])

print()

print(registry.get_tool("anomaly").run()["rows"])