import cv2  

import os

model_path = os.path.join(os.path.dirname(__file__), '..', 'models', 'haarcascade_frontalface_default.xml')
haar_cascade = cv2.CascadeClassifier(model_path)   # Loading Algorithm 

cam = cv2.VideoCapture(0)   # Changed to 0 as it's the default camera index for most users

while True:  # Infinite loop
    
    ret, img = cam.read()  # Reading frame from camera 
    
    if not ret or img is None:
        print("Error: Could not read frame from camera.")
        break
        
    grayImg = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)  # Converting color image to grayscale image
    
    faces = haar_cascade.detectMultiScale(grayImg, 1.3, 4)  # Getting coordinates
    
    for (x, y, w, h) in faces:
        cv2.rectangle(img, (x, y), (x + w, y + h), (0, 255, 0), 9)  # Drawing a rectangle

    cv2.imshow("FaceDetection", img)  # Display the frame

    key = cv2.waitKey(10)
    print(key)
    if key == 27:  # Escape key to exit
        break

cam.release()
cv2.destroyAllWindows()
