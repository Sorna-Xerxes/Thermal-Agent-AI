class ExecutionEngine:

    """
    Executes one or more tools.
    """

    def __init__(self, registry):

        self.registry = registry

    def execute(self, tool_names):

        results = []

        for tool_name in tool_names:

            tool = self.registry.get_tool(tool_name)

            if tool is None:

                results.append({

                    "tool": tool_name,

                    "status": "error",

                    "message": "Tool not found"

                })

                continue

            results.append(

                tool.run()

            )

        return results