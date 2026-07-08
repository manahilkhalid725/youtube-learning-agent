from agent.planner import Planner
from llm.gemini import ask_gemini
from services.learning_service import LearningService
from agent.state import AgentState
import traceback


class Agent:

    def __init__(self):
        self.planner = Planner()
        self.learning_service = LearningService()
        self.state = AgentState()

    def run(self, user_input: str):

        try:
            # ----------------------------
            # Step 1: Planner decides
            # ----------------------------
            decision = self.planner.decide(user_input)

            print("\n========== PLANNER ==========")
            print(decision)
            print("=============================\n")

            tool = decision.get("tool")
            query = decision.get("query", user_input)

            # ----------------------------
            # Step 2: Execute Workflow
            # ----------------------------
            if tool == "youtube_search":
                return self.learning_service.learn_topic(
                    query,
                    self.state
                )

            # ----------------------------
            # Step 3: Normal Chat
            # ----------------------------
            return ask_gemini(query)

        except Exception as e:

            print("\n========== FULL ERROR ==========")
            traceback.print_exc()
            print("================================\n")

            return {
                "success": False,
                "message": str(e)
            }