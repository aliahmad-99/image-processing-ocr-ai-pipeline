import cv2

if __name__ == '__main__':
    cap = cv2.VideoCapture(0)

    if not cap.isOpened():
        print("❌ Camera not accessible")
    else:
        ret, frame = cap.read()
        if ret:
            cv2.imshow("Webcam Test", frame)
            cv2.waitKey(0)
            cv2.destroyAllWindows()
        else:
            print("❌ Failed to read frame")

    cap.release()
