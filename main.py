import cv2
import matplotlib.pyplot as plt

def apply_colour_filter(image, filter):
    filtered_image = image.copy()
    if filter == "red":
        #Green chanel set to zero
        filtered_image[:, :, 1]=0
        filtered_image[:, :, 0]=0 #Setting blue to zero
    elif filter == "blue":
        filtered_image[:, :, 2]=0
        filtered_image[:, :, 1]=0
    elif filter == "green":
        filtered_image[:, :, 2]=0
        filtered_image[:, :, 0]=0 
    elif filter == "increase red":
        filtered_image[:, :, 2]=cv2.add(filtered_image[:, :, 2], 50) # Increasing red intensity
    elif filter == "decrease blue":
        filtered_image[:, :, 0]=cv2.subtract(filtered_image[:, :, 0], 50) # Decrease blue intensity
    return filtered_image 
           

image=cv2.imread('image.jpg')
if image is None:
    print("Error: Could not read the image.")
else:
    filter="original"
    print("Press the following keys to apply the filters:") 
    print("r: Red Tint") 
    print("b: Blue Tint")   
    print("g: Green Tint") 
    print("i: Increasing Red Intensity")
    print("d: Decreasing Blue Intensity")  
    print("q: Quit") 
    
    while True:
        filtered_image = apply_colour_filter(image, filter)
        cv2.imshow("Filtered image", filtered_image)
        key=cv2.waitKey(0) & 0xFF
        if key==ord('r'):
            filter="red"
        elif key==ord('b'):
            filter="blue" 
        elif key==ord('g'):
            filter="green" 
        elif key==ord('i'):
            filter="increase red"
        elif key==ord('d'): 
            filter="decrease blue"        
        elif key==ord('q'):
            print("Exiting...")
            break
        else:
            print("Invalid key pressed. Please try again.")
    cv2.destroyAllWindows()      
                
               
