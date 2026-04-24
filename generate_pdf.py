from fpdf import FPDF

# Project Data
projects = [
    {
        "id": "01",
        "title": "Face Detection",
        "category": "Computer Vision",
        "non_tech": "This program turns on your webcam and draws a green rectangle around any human face it sees in real-time. It's a foundational application of computer vision used in security cameras and photo apps.",
        "tech": "Uses OpenCV and the pre-trained Haar Cascade classifier ('haarcascade_frontalface_default.xml') to scan grayscale frames and detect facial features rapidly."
    },
    {
        "id": "02",
        "title": "Face Recognition (Web App)",
        "category": "Computer Vision",
        "non_tech": "A full-fledged system that can learn your face. You take 100 photos of yourself, the system trains on them, and then it can identify you by name on a live camera feed.",
        "tech": "Built with Flask. It uses OpenCV to crop faces and trains an LBPH (Local Binary Patterns Histograms) Face Recognizer model to map facial textures to IDs."
    },
    {
        "id": "03",
        "title": "Emotion Recognition",
        "category": "Computer Vision",
        "non_tech": "Analyzes your facial expressions through a webcam to guess how you are feeling (e.g., Happy, Sad, Angry, Neutral).",
        "tech": "Utilizes the facial-emotion-recognition library along with OpenCV to capture video frames and run inference on a pre-trained emotion detection model."
    },
    {
        "id": "04",
        "title": "Color Tracking",
        "category": "Computer Vision",
        "non_tech": "This script tracks a specific color (red) moving across the camera. It calculates the center of the object and can output directional commands (Left, Right, Front, Stop) based on its position, useful for basic robotics.",
        "tech": "Converts BGR frames to HSV space, applies a color mask, uses morphological operations (erode/dilate) to reduce noise, and calculates image moments to find the contour center."
    },
    {
        "id": "05",
        "title": "MobileNet Object Recognition",
        "category": "Computer Vision",
        "non_tech": "A highly efficient AI that can identify 20 different types of common objects (like cars, people, dogs, chairs) in real-time video.",
        "tech": "Uses a pre-trained MobileNet Single Shot Detector (SSD) model via Caffe. OpenCV's dnn (Deep Neural Network) module is used to run forward passes on image blobs."
    },
    {
        "id": "06",
        "title": "Traffic Car Detection",
        "category": "Computer Vision",
        "non_tech": "Designed for traffic cameras, it detects moving cars on a road and counts them. If traffic is too heavy (e.g., more than 8 cars), it triggers a 'Red Signal' warning.",
        "tech": "Uses OpenCV and a custom 'cars.xml' Haar Cascade model trained specifically on rear/front views of vehicles in traffic."
    },
    {
        "id": "07",
        "title": "License Plate Reader",
        "category": "OCR & Extraction",
        "non_tech": "Takes a photo of a car and automatically extracts the text written on its license plate.",
        "tech": "Applies Canny edge detection and contour approximation to isolate rectangular shapes (the plate), then passes the cropped region to Google's Tesseract OCR engine."
    },
    {
        "id": "08",
        "title": "Text Extraction (OCR)",
        "category": "OCR & Extraction",
        "non_tech": "A utility tool that scans an image containing text (like a scanned document) and converts it into a digital, editable text file.",
        "tech": "Uses Python Imaging Library (PIL) to load the image and PyTesseract for optical character recognition, outputting to a standard .txt file."
    },
    {
        "id": "09",
        "title": "Plant Disease AI",
        "category": "Predictive Models",
        "non_tech": "A tool for farmers and gardeners. You upload a picture of a plant leaf, and the AI will tell you if the plant is healthy or suffering from one of many diseases.",
        "tech": "A custom Convolutional Neural Network (CNN) built with Keras. Uses Batch Normalization and Dropout to prevent overfitting on the dataset. Includes a Tkinter GUI."
    },
    {
        "id": "10",
        "title": "Image Classifier (Thanos vs Joker)",
        "category": "Predictive Models",
        "non_tech": "A fun, custom-trained AI model that looks at an image and decides whether it is a picture of the Marvel villain Thanos or the DC villain Joker.",
        "tech": "Binary classification CNN using Keras. Uses ImageDataGenerator for data augmentation to train a robust model on a small dataset."
    },
    {
        "id": "11",
        "title": "Traffic Sign Recognition",
        "category": "Predictive Models",
        "non_tech": "An AI system that can look at a photo of a European traffic sign and accurately categorize it into one of 43 classes (like Speed Limit, Stop, No Entry).",
        "tech": "A deep CNN architecture using Conv2D and MaxPool2D layers. The user interface is built with PyQt5 for a professional desktop application feel."
    },
    {
        "id": "12",
        "title": "Email Spam Detector",
        "category": "Data Science",
        "non_tech": "A web app where you can type in a message or email, and the AI will tell you if it's a legitimate message ('Ham') or annoying 'Spam'.",
        "tech": "Natural Language Processing (NLP) pipeline using NLTK for stemming/stop-words, CountVectorizer for text vectorization, and a Multinomial Naive Bayes classifier via Scikit-Learn."
    },
    {
        "id": "13",
        "title": "Heart Disease Prediction",
        "category": "Data Science",
        "non_tech": "A medical diagnostic tool. By entering patient details like age, chest pain type, and resting heart rate, it predicts the likelihood of heart disease.",
        "tech": "Uses Pandas for data preprocessing and LabelEncoding, followed by a Gaussian Naive Bayes classifier from Scikit-Learn. Achieves ~82% accuracy."
    },
    {
        "id": "14",
        "title": "Titanic Survival Prediction",
        "category": "Data Science",
        "non_tech": "A historical data analysis project that predicts whether a passenger on the Titanic would have survived based on their age, gender, ticket class, and fare.",
        "tech": "Involves extensive Exploratory Data Analysis (EDA) using Seaborn/Missingno to handle missing values, followed by a GaussianNB model for classification."
    },
    {
        "id": "15",
        "title": "AI Snake Game",
        "category": "Games",
        "non_tech": "A self-playing version of the classic Nokia Snake game. An AI agent controls the snake to eat apples and grow without ever hitting the walls or itself.",
        "tech": "Built using PyGame. The AI utilizes pathfinding algorithms (Hamiltonian cycles/Greedy solvers) written in C++ (or Python) to calculate perfect, collision-free paths."
    }
]

class PDF(FPDF):
    def header(self):
        # Arial bold 15
        self.set_font('Arial', 'B', 24)
        # Title
        self.cell(0, 20, 'AI Projects Portfolio', 0, 1, 'C')
        self.set_font('Arial', 'I', 12)
        self.cell(0, 10, 'Comprehensive Overview of 15 Machine Learning & Vision Systems', 0, 1, 'C')
        self.ln(10)

    def footer(self):
        # Position at 1.5 cm from bottom
        self.set_y(-15)
        # Arial italic 8
        self.set_font('Arial', 'I', 8)
        # Page number
        self.cell(0, 10, f'Page {self.page_no()}/{{nb}}', 0, 0, 'C')

    def chapter_title(self, title, category):
        self.set_font('Arial', 'B', 16)
        self.set_fill_color(200, 220, 255)
        self.cell(0, 10, f' {title}', 0, 1, 'L', 1)
        self.set_font('Arial', 'I', 10)
        self.set_text_color(100, 100, 100)
        self.cell(0, 6, f' Category: {category}', 0, 1, 'L')
        self.set_text_color(0, 0, 0)
        self.ln(4)

    def chapter_body(self, non_tech, tech):
        self.set_font('Arial', 'B', 12)
        self.cell(0, 6, 'Non-Technical Summary:', 0, 1)
        self.set_font('Arial', '', 12)
        self.multi_cell(0, 6, non_tech)
        self.ln(4)
        
        self.set_font('Arial', 'B', 12)
        self.cell(0, 6, 'Technical Implementation Details:', 0, 1)
        self.set_font('Arial', '', 12)
        self.multi_cell(0, 6, tech)
        self.ln(10)

# Instantiation of inherited class
pdf = PDF()
pdf.alias_nb_pages()
pdf.add_page()
pdf.set_font('Times', '', 12)

for p in projects:
    pdf.chapter_title(f"{p['id']}. {p['title']}", p['category'])
    pdf.chapter_body(p['non_tech'], p['tech'])

# Save the pdf
output_path = r"c:\Users\jaisu\Desktop\ai\code\AI_Projects_Overview.pdf"
pdf.output(output_path, 'F')
print(f"PDF successfully generated at: {output_path}")
