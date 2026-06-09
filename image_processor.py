import cv2 as cv
import numpy as np
from tkinter import Tk, filedialog


Tk().withdraw()
file_path = filedialog.askopenfilename()

img = cv.imread(file_path)

if img is None:
    print("Could not load image!")
    exit()

print("\n===== IMAGE PROCESSING APP =====")
print("1. Original")
print("2. Grayscale")
print("3. Blur")
print("4. Edge Detection")
print("5. Sharpen")
print("6. Threshold")
print("7. HSV")
print("8. Resize")
print("9. Rotate")
print("10. Contours")
print("11. Invert Colors")
print("12. Brighten")
print("13. Darken")
print("14. Gaussian Blur")
print("15. Median Blur")
print("16. Emboss")
print("17. Color Detection")
print("18. Background Removal")
print("19. Gemstone Classification")

choice = input("\nEnter choice: ")

if choice == "1":
    output = img


elif choice == "2":
    output = cv.cvtColor(img, cv.COLOR_BGR2GRAY)


elif choice == "3":
    output = cv.blur(img, (10,10))


elif choice == "4":
    gray = cv.cvtColor(img, cv.COLOR_BGR2GRAY)
    output = cv.Canny(gray,100,200)


elif choice == "5":
    kernel = np.array([[0,-1,0],
                       [-1,5,-1],
                       [0,-1,0]])
    output = cv.filter2D(img,-1,kernel)


elif choice == "6":
    gray = cv.cvtColor(img, cv.COLOR_BGR2GRAY)
    _, output = cv.threshold(gray,127,255,cv.THRESH_BINARY)


elif choice == "7":
    output = cv.cvtColor(img, cv.COLOR_BGR2HSV)
elif choice == "8":
    output = cv.resize(img,(300,300))


elif choice == "9":
    output = cv.rotate(img,cv.ROTATE_90_CLOCKWISE)


elif choice == "10":
    gray = cv.cvtColor(img, cv.COLOR_BGR2GRAY)
    edges = cv.Canny(gray,100,200)

    contours,_ = cv.findContours(
        edges,
        cv.RETR_EXTERNAL,
        cv.CHAIN_APPROX_SIMPLE
    )

    output = img.copy()
    cv.drawContours(output,contours,-1,(0,255,0),2)


elif choice == "11":
    output = cv.bitwise_not(img)


elif choice == "12":
    output = cv.convertScaleAbs(img, alpha=1, beta=50)


elif choice == "13":
    output = cv.convertScaleAbs(img, alpha=1, beta=-50)


elif choice == "14":
    output = cv.GaussianBlur(img,(15,15),0)


elif choice == "15":
    output = cv.medianBlur(img,5)


elif choice == "16":
    kernel = np.array([[-2,-1,0],
                       [-1,1,1],
                       [0,1,2]])
    output = cv.filter2D(img,-1,kernel)


elif choice == "17":

    hsv = cv.cvtColor(img, cv.COLOR_BGR2HSV)

    color = input("Enter color (red/green/blue): ")

    if color == "red":
        lower = np.array([0,120,70])
        upper = np.array([10,255,255])

    elif color == "green":
        lower = np.array([40,50,50])
        upper = np.array([80,255,255])

    elif color == "blue":
        lower = np.array([100,150,0])
        upper = np.array([140,255,255])

    else:
        print("Invalid color")
        exit()

    mask = cv.inRange(hsv, lower, upper)
    output = cv.bitwise_and(img, img, mask=mask)

elif choice == "18":

    gray = cv.cvtColor(img, cv.COLOR_BGR2GRAY)

    _, mask = cv.threshold(
        gray,
        180,
        255,
        cv.THRESH_BINARY
    )

    output = cv.bitwise_and(img, img, mask=mask)


elif choice == "19":

    hsv = cv.cvtColor(img, cv.COLOR_BGR2HSV)

    mean_hue = np.mean(hsv[:,:,0])

    if mean_hue < 10:
        stone = "Ruby"

    elif mean_hue < 35:
        stone = "Topaz"

    elif mean_hue < 90:
        stone = "Emerald"

    else:
        stone = "Sapphire"

    print("\n===== GEMSTONE REPORT =====")
    print("Predicted Gemstone :", stone)
    print("Average Hue :", round(mean_hue,2))

    output = img.copy()

    cv.putText(
        output,
        stone,
        (30,50),
        cv.FONT_HERSHEY_SIMPLEX,
        1,
        (0,255,0),
        2
    )

else:
    print("Invalid Choice")
    exit()

cv.imshow("Output", output)

cv.imwrite("output.jpg", output)

print("Output saved as output.jpg")

cv.waitKey(0)
cv.destroyAllWindows()