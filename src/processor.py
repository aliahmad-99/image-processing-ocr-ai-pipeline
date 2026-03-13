
from image_processor import ImagePreprocessor, AppController

class Processor(ImagePreprocessor):
    def __init__(self):
        super().__init__(None)

    def reset(self):
        self.set_image(self.get_original_image())

    def answer_pipeline(self):
        img = self.get_original_image()

        answer_pipe = AppController()
        try:
            answer = answer_pipe.run_pipeline(image_data=img)
            return answer
        except Exception as exp:
            return f"Failed {exp}"
