class ResponseFormatter:

    """
    Formats planner output.
    """

    @staticmethod
    def format(question, tool_results):

        return {

            "question": question,

            "tool_count": len(tool_results),

            "results": tool_results

        }