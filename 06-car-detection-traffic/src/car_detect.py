import cv2 
import os

import imutils  

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

cascade_src = os.path.join(BASE_DIR, 'models', 'cars.xml') #load the XML alg

car_cascade = cv2.CascadeClassifier(cascade_src) 

cam=cv2.VideoCapture(0)  

while True:

    _,img=cam.read()   
    
    img=imutils.resize(img,width=500)  
    
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY) 
    
    cars = car_cascade.detectMultiScale(gray, 1.1, 1)  
    
    for (x,y,w,h) in cars:
        cv2.rectangle(img,(x,y),(x+w,y+h),(0,255,0),10) 
        
    cv2.imshow("Frame", img)   
    
    b=str(len(cars))
    a= int(b)
    n=a
    print("------------------------------------------------")
    print ("North: %d "%(n))
    if n>=8:
        print ("North More Traffic, Please on the RED Signal")
    else:
        print ("no traffic")
    if cv2.waitKey(33) == 27:
        break

cam.release()
cv2.destroyAllWindows()

