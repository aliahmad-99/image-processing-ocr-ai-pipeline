import cv2


class ImageInput:

    @classmethod
    def load_image(cls, img_path):
        """Load an image from a given path."""
        if img_path:
          image_data = cv2.imread(img_path) #reads the image from disk. This function loads it in BGR format by default.
          if image_data is None:
            raise ValueError("Image not found or invalid.")
          return image_data
        else:
            raise ValueError("Image path is not provided.")

    @classmethod
    def capture_from_camera(cls):
        """Capture an image using the camera (for real-time input)."""
        cap = cv2.VideoCapture(0)
        if not cap.isOpened():
            raise Exception("Cannot access camera.")
        try:
            ret, frame = cap.read()
            if not ret or frame is None:
                raise Exception("Failed to capture image.")
            return frame
        finally:
            cap.release()

