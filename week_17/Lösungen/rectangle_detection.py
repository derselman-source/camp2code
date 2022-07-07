import cv2
import numpy as np
import base64
import matplotlib.pyplot as plt

# Solution B1
def color_filter(image, h_low=0, s_low=0, v_low=45,
                        h_up=255, s_up=40, v_up=160):
    # Convert to HSV 
    hsv = cv2.cvtColor(image, cv2.COLOR_RGB2HSV)

    # Define lower and upper boundary
    lower = np.array([h_low, s_low, v_low])
    upper = np.array([h_up, s_up, v_up])

    # Filter where color is in range of lower and upper boundary
    mask = cv2.inRange(hsv, lower, upper)

    # Black white image, where everything is black except the color in the given range
    result = cv2.bitwise_and(image, image, mask=mask)

    return result

# Solution B3
def detect_plate(image, lower=100, upper=200, epsilon=0.018):

    # Copy the Image
    image_contours = image.copy()

    # Blur and edge detection
    blur = cv2.medianBlur(image_contours,3)
    edges = cv2.Canny(blur.copy(), lower, upper)

    # Find biggest square
    plate, _ = biggest_contour(edges, epsilon=epsilon)
    if plate.any(): 
        cv2.drawContours(image_contours, [plate], 0, (0,255,0), 3)

    return image_contours, plate


def show_image(image:np.array, color_space="rgb", cmap="gray", figsize=(15, 10)):
    """Plots the given image. You can specify which color-space the image is in.
    You can choose between RGB (default) an BGR. Grayscale images work with both options. 

    Args:
        image (np.array): Image which should be displayed
        color_space (str, optional): Specifies the color-space of the image. Defaults to "rgb".
        cmap (str, optional): Colormap for grayscale images. See documentation of matplotlib for other values. Defaults to "gray".
        figsize (tuple, optional): Sets the size of the plottet figure. Defaults to (15, 10).
    """
    plt.figure(figsize = figsize)
    if color_space == "rgb":
        plt.imshow(image, cmap=cmap)
    elif color_space == "bgr":
        plt.imshow(image[:,:, ::-1], cmap=cmap)
        
def biggest_contour(image: np.array, epsilon: float=0.018):
    """Finds contours in an binary-image an returns the 
    corner points and the area of the biggest rectangle 
    detected in the image. Caution: Does not work with color images!

    Args:
        image (np.array): image where rectangles should be detected
        epsilon: Parameter specifying the approximation accuracy. This is the maximum distance between the original curve and its approximation

    Returns:
        corners_biggest_object: np.array with the corner points of the biggest rectangle (unordered)
        max_area: area of the biggest rectangle in pixels
    """
    contours, _ = cv2.findContours(image, cv2.RETR_LIST, cv2.CHAIN_APPROX_SIMPLE) #cv2.RETR_EXTERNAL
    corners_biggest_object = np.zeros((4, 2), dtype="float32")
    max_area = 0

    for cnt in contours:
        # Area of the found objects
        area = cv2.contourArea(cnt)

        # Perimeter of the object 
        peri = cv2.arcLength(cnt, True)

        # smoothing of original contour
        approx = cv2.approxPolyDP(cnt, epsilon*peri, True)


        if area > max_area and len(approx) == 4:
            corners_biggest_object = approx
            max_area = area
    return corners_biggest_object, max_area

def order_corner_points(points: np.array):
    """Given a numpy array with the coordinates of 4 corner points
    this function orders the point from lower left clockwise. This is the
    order which is needed for the function warp_perspective()!

    1 --------- 2
    |           |
    |           |
    |           |
    0---------- 3

    Args:
        points (np.array): corner points of a detected rectangle

    Returns:
        np.array: array with the ordered points
    """
    points = points.reshape(4,2)
    rect = np.zeros((4, 2), dtype="float32")

    point_sum = points.sum(axis=1)
    rect[3] = points[np.argmax(point_sum)]
    rect[1] = points[np.argmin(point_sum)]
    
    point_diff = np.diff(points, axis=1)
    rect[2] = points[np.argmin(point_diff)]
    rect[0] = points[np.argmax(point_diff)]

    return rect

def show_points(image: np.array, points:np.array):
    """Adds points in the given image at the given coordinates

    Args:
        image (np.array): Image in which the points should be added
        coords (np.array): Array of x,y coordinates

    Returns:
        np.array: Image with points
    """
    points = points.reshape(4,2).astype(int)
    image_copy = image.copy()
    for i, c in enumerate(points):
        print(c)
        image_copy = cv2.putText(image_copy, str(i), c, cv2.FONT_HERSHEY_SIMPLEX, fontScale = 1, color=(0, 255, 0), thickness=2)
    
    show_image(image_copy)

def warp_perspective(image:np.array, corner_points: np.array, width: int=595, height: int=842): 
    """Warps the perspective of skewed image to a front view.

    Args:
        image (np.array): Image with the region which should be warped
        corner_points (np.array): corner points of the region which should be warped
        width (int, optional): Width of the new front view image. Defaults to 595.
        height (int, optional): Height of the new front view image.

    Returns:
        np.array: Warped region of interest.
    """
    warped_points = np.array([[0, height], [0,0], [width, 0], [width, height]], dtype="float32")
    M = cv2.getPerspectiveTransform(corner_points, warped_points)
    warped_image = cv2.warpPerspective(image, M, (width, height))
    #warped_image = np.fliplr(warped_image)
    return warped_image

def image_to_numpy(image: list):
    """This function converts a Base64 string to a numpy array,
    so we can use openCV funtions for processing.
    In websites images are often loaded in Base64 format.
    (so you can embed them in the code and save a request)

    Args:
        image (list): List with the image as Base64 string at index 0 (after a comma)

    Returns:
        np.array: Image as numpy array in RGB format
    """

    encoded_data = image[0].split(',')[1]
    nparr = np.frombuffer(base64.b64decode(encoded_data), np.uint8)
    img = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
    img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    return img