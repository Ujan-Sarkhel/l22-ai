import cv2

def interactive_filtering():
    image = cv2.imread('exp.jpg')
    if image is None:
        print("Error: Image not found.")
        return
    
    gray=cv2.cvtColor(image,cv2.COLOR_BGR2GRAY)
    print("Press the following keys to apply filters:")
    print("'o': Original image")
    print("'s': Apply Sobel edge detection")
    print("'c': Apply Canny edge detection")
    print("'g': Apply Gaussian blur")
    print("'m': Apply median filtering")
    print("'q': Quit the program")

    while True:
        cv2.imshow("Interactive Filtering", gray)
        key=cv2.waitKey(0)
        if key==ord('o'):
            cv2.imshow("Interactive Filtering", gray)
        elif key==ord('s'):
            sobelx=cv2.Sobel(gray,cv2.CV_64F,1,0,ksize=5)
            sobely=cv2.Sobel(gray,cv2.CV_64F,0,1,ksize=5)
            sobel=cv2.magnitude(sobelx,sobely)
            cv2.imshow("Interactive Filtering", sobel.astype('uint8'))
        elif key==ord('c'):
            canny=cv2.Canny(gray,100,200)
            cv2.imshow("Interactive Filtering", canny)
        elif key==ord('g'):
            gaussian=cv2.GaussianBlur(gray,(5,5),0)
            cv2.imshow("Interactive Filtering", gaussian)
        elif key==ord('m'):
            median=cv2.medianBlur(gray,5)
            cv2.imshow("Interactive Filtering", median)
        elif key==ord('q'):
            break

    cv2.destroyAllWindows()
if __name__ == "__main__":
    interactive_filtering() 
