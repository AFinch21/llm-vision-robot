"""
This class controls the robot's interaction with images from it's camera.
The goal is to create a class that feeds images from the camera to a VLM / decision model
and allow the robot to act on it. Quite ambitious.
"""

from src.model.schema import ImageDecisionRequest, ImageDecisionResponse

class VisionController():
    """
    Feeds images to VLM / decision model, returns action for robot.
    """

    def ingest_image(self, image) -> ImageDecisionRequest:
        """
        This methods acts as a basic pipeline from camera --> image --> model request.
        """

        # im_req = ImageDecisionRequest(
        #     image = parsed_image
        #     instruction = "Make a decision based on this image"
        # )

        pass

    def get_decision_from_model(self, request: ImageDecisionRequest) -> ImageDecisionResponse:
        """
        This method sends an image to a model for a decision on how to guide the robot.
        """
        pass

    def drive_robot(self, decision: ImageDecisionResponse) -> None:
        """
        This function takes a decision, based on the current plan step, and executes robot movement
        """

        pass

    def run_image_decision_pipeline(self, step_command: str) -> None:
        """
        Run the pipeline from taking an image, sending it to a decision mode, and translating it into robot action
        """

        # Ingest the image from the capture source
        #image_request = self.ingest_image(image)

        # Send image and prompt to a model to get a decision
        #decision = self.get_decision_from_model(image_request)

        # Relay decision to robot
        # self.drive_robot(decision)

        pass


if __name__ == "__main__":
    print("test")
    test_request = ImageDecisionRequest(
        image = "test"
    )

    print(test_request)