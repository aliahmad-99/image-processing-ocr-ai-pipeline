import cv2
import numpy as np
import re
import openai
import pytesseract
from input import ImageInput

class OCRProcessor:
    def __init__(self, image_data):
        self.image = image_data
        self.extracted_text = ""

    def perform_ocr(self):
        """Extract text from the image using Tesseract OCR."""
        self.extracted_text = pytesseract.image_to_string(self.image)
        return self.extracted_text


class AnswerEngine:
    def __init__(self, question_text):
        self.question_text = question_text
        self.answer = ""

    def query_gpt(self, api_key):
        """Send the question to OpenAI's GPT model and get the answer."""
        openai.api_key = api_key
        response = openai.Completion.create(
            engine="text-davinci-003",  # You can choose a different model
            prompt=self.question_text,
            max_tokens=150
        )
        self.answer = response.choices[0].text.strip()
        return self.answer

    def search_and_extract(self):
        """Search for the answer online (optional feature using web scraping)."""
        return "Answering from web search (not implemented)"


class QuestionParser:
    def __init__(self, raw_text):
        self.raw_text = raw_text
        self.clean_question = ""

    def clean_text(self):
        """Clean the text, remove extra spaces and non-relevant characters."""
        self.clean_question = re.sub(r'\s+', ' ', self.raw_text.strip())  # Replace multiple spaces with one
        self.clean_question = re.sub(r'[^\w\s\?\.\!\,]', '', self.clean_question)  # Remove special characters
        return self.clean_question

    def detect_question_type(self):
        """Identify the type of the question (optional)."""
        if '?' in self.clean_question:
            return "Question Detected"
        else:
            return "Not a question"


class ImagePreprocessor:
    def __init__(self, image_data):
        self.original_image = image_data
        self.processed_image = None

    def set_image(self, img):
        self.original_image = img
        self.processed_image = img.copy()

    def get_original_image(self):
        return self.original_image

    def get_processed_image(self):
        return self.processed_image

    def convert_to_grayscale(self):
        """Convert the image to grayscale."""
        self.processed_image = cv2.cvtColor(self.original_image, cv2.COLOR_BGR2GRAY)#COLOR_BGR2GRAY doesn't just average the channels
        #but uses a weighted sum that refelcts better how humans see brightness
        return self.processed_image

    def binarize(self, threshold=150):
        """Binarize the image using a simple thresholding."""
        _, self.processed_image = cv2.threshold(self.processed_image, threshold, 255, cv2.THRESH_BINARY)
        return self.processed_image

    def denoise(self):
        """Apply Gaussian blur to remove noise."""#It’s a low-pass filter, meaning it removes high-frequency content like noise and sharp edges that could confuse OCR.
        self.processed_image = cv2.GaussianBlur(self.processed_image, (5, 5), 0) #Kernel size (5, 5) determines how large the blur neighborhood is.
        #The final 0 is the standard deviation in X, and OpenCV automatically adjusts the Y value accordingly.
        return self.processed_image

    def deskew(self):
        """Deskew the image if it’s rotated."""
        coords = np.column_stack(np.where(self.processed_image > 0))#np.where enables to find all non 0 pixels (areas with content), to find where the text is
        #np.column_stack Stacks the X and Y coordinates side-by-side, to get the coordinates of all non-zero pixels.
        angle = cv2.minAreaRect(coords)[-1] #Finds the minimum-area bounding box around all the non-zero pixels. This box might be rotated.
        #The function returns a rotated rectangle. We extract the rotation angle with [-1]
        if angle < -45:
            angle = -(90 + angle)
        else:
            angle = -angle
        (h, w) = self.processed_image.shape[:2]
        center = (w // 2, h // 2)
        matrix = cv2.getRotationMatrix2D(center, angle, 1.0)
        self.processed_image = cv2.warpAffine(self.processed_image, matrix, (w, h), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
        return self.processed_image

    def edge_detect(self):
        gray = cv2.cvtColor(self.processed_image, cv2.COLOR_BGR2GRAY)
        edges = cv2.Canny(gray, 100, 200)
        self.processed_image = cv2.cvtColor(edges, cv2.COLOR_GRAY2BGR)
        return self.processed_image


class AppController:
    def __init__(self):
        self.image_input = None
        self.image_preprocessor = None
        self.ocr_processor = None
        self.question_parser = None
        self.answer_engine = None

    def run_pipeline(self, image_data=None, image_path=None):
        """Run the whole pipeline: input -> processing -> answer."""
        # Step 1: Input Image
        if image_data is None:
            image_data = ImageInput.load_image(image_path)

        # Step 2: Preprocessing
        self.image_preprocessor = ImagePreprocessor(image_data)
        preprocessed_image = self.image_preprocessor.convert_to_grayscale()
        preprocessed_image = self.image_preprocessor.denoise()
        preprocessed_image = self.image_preprocessor.deskew()

        # Step 3: OCR (Extract Text)
        self.ocr_processor = OCRProcessor(preprocessed_image)
        extracted_text = self.ocr_processor.perform_ocr()

        # Step 4: Text Cleaning
        self.question_parser = QuestionParser(extracted_text)
        cleaned_question = self.question_parser.clean_text()

        # Step 5: Get the Answer
        self.answer_engine = AnswerEngine(cleaned_question)
        answer = self.answer_engine.query_gpt("your_openai_api_key_here")  # Replace with your key

        return answer

    def display_answer(self, answer):
        """Display the final answer."""
        print(f"Answer: {answer}")