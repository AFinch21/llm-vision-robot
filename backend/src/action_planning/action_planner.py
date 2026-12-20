"""
This class builds action plans for the robot, based on an imput from a user
"""
from typing import Deque, List, Optional, Tuple


from src.model.schema import ActionPlan, PlanStep

class ActionPlanFactory():
    """
    This class creates action plans, which the robot iterates over.
    """

    def create_action_plan(self, intelligent_parsing: bool, task: str, instructions: str) -> ActionPlan:
        """
        Fit a list of commands to an action plan.
        """

        command_list = self.parse_instructions_to_steps(
            intelligent_parsing,
            instructions
        )

        action_plan = ActionPlan(
            task=task
        )

        for step_num, command in enumerate(command_list):
            step = self.create_plan_step(step_num, command)
            action_plan.steps.append(step)

        return action_plan

    def create_plan_step(self, step_num, action: str) -> PlanStep:
        """
        Instantiate a single PlanStep class
        """
        return PlanStep(
            step_num=step_num,
            action=action
        )

    def parse_instructions_to_steps(self, intelligent_parsing: bool, command: str) -> list:
        """
        This method translates a string command from a user to a list of steps.
        Input is a string, which will be parsed into a list of actions.
        This parsing may be done determinisitically or by an LLM.
        """

        # TODO: Add LLM parsing
        # if intelligent_parsing:
            # commands = self.parse_command_to_steps(command)
            # return commands

        # We deterministically parse the command - currently assuming a split by comma
        command_list = command.split(",")

        return command_list


if __name__ == "__main__":

    from src.action_planning.action_runner import ActionPlanRunner

    apf = ActionPlanFactory()

    task = """
    Your task is to check if my white sock is on my bedroom floor.
    You are currently just outside my bedroom door. 
    Go in, look for the sock, and drive up to it so I can see it on camera.
    """

    instructions = """
    Go through the door into the bedroom,locate the white sock on the floor,move towards and stop in front of the sock
    """

    action_plan = apf.create_action_plan(
        intelligent_parsing=False,
        task=task,
        instructions=instructions
    )

    print(action_plan)

    apr = ActionPlanRunner()

    apr.execute_task(action_plan)








