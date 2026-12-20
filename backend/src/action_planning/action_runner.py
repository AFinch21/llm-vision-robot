"""
This class executes the action plan build for it by action_planner
"""
from typing import Deque, List, Optional, Tuple
import time

from src.model.schema import ActionPlan, PlanStep

class ActionPlanRunner():
    """
    This class executes an action plan.
    We have an overarching task, which is made up of steps.
    While the task not complete, we run each step.
    While the step is not complete, we retry each step.
    """

    def __init__(
        self
        ):
        self.action_plan = None
        self.task_complete = False
        self.step_complete = False

    def execute_task(self, action_plan: ActionPlan):
        """
        Wraps run action plan and runs action plan until task is complete
        """

        self.action_plan = action_plan
        
        while not self.task_complete:
            print("Starting task...")
            self.run_action_plan()
        
        print("Task complete!")

    def run_action_plan(self) -> None:
        """
        Pipeline for running an action plan.
        For each step, we run a loop until the step is complete.
        We set last step completion to false for each step.
        When step is compelte, the action loop steps step completion to True, we move to next stept.
        """

        for step in self.action_plan.steps:

            self.step_complete = False
            
            self.run_action_loop(step)
        
        print(f"Action plan done, setting task to complete!")

        self.task_complete = True


    def run_action_loop(self, step) -> None:
        """
        Action loop runs for each individual step.
        While the step is not complete, we run the decision pipeline to complete the step.
        We include evaluate_step_completion to work out whether the step is complete.
        """

        while not self.step_complete:

            # TODO: implement the runner for executing the step. This is where vision controller comes in
            # run_image_decision_pipline(step.action)

            # For now, simulate the decision pipline with a .sleep()
            time.sleep(2.5)

            self.evaluate_step_completion(step)
        


    def evaluate_step_completion(self, step: PlanStep) -> bool:
        """
        This method checks the current state of the agnet / robot against the latest step.
        If the step is judged to have been completed, we set step complete = True
        """

        print(f"Evaluating step action: {step}")

        time.sleep(2.5)

        print(f"Step Complete!")

        self.step_complete = True

        return 



