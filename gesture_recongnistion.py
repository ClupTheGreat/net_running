# Example input data for hand gesture recognition
# {
#   handedness: [
#     [{ index: 1, score: 0.9840, categoryName: "Left" }]
#   ],
#   landmarks: [
#     [
#       { x: 0.6389, y: 0.6712, z: -0.00000034 }, // #0 WRIST (normalized [0.0, 1.0])
#       { x: 0.6346, y: 0.5364, z: -0.06984 },    // #1 THUMB_CMC
#       // ... 21 normalized landmarks per detected hand (#0..#20)
#     ]
#   ],
#   worldLandmarks: [
#     [
#       { x: 0.0675, y: 0.0311, z: 0.0552 },      // #0 WRIST (3D meters from hand center)
#       { x: 0.0632, y: -0.0038, z: 0.0209 },     // #1 THUMB_CMC
#       // ... 21 world landmarks per detected hand (#0..#20)
#     ]
#   ]
# }


def finger_direction(landmarks):
    """
    Determines the direction of each finger based on the hand landmarks.
    
    Args:
        landmarks: List of landmarks for a single hand.
        
    Returns:
        dict: A dictionary containing the direction of each finger.
    """
    directions = {}
    
    # Calculate the direction for each finger
    directions['thumb'] = ((landmarks[0][4].y - landmarks[0][2].y), (landmarks[0][4].x - landmarks[0][2].x))  # Thumb tip - Thumb MCP
    directions['index'] = ((landmarks[0][8].y - landmarks[0][5].y), (landmarks[0][8].x - landmarks[0][5].x))  # Index tip - Index MCP
    directions['middle'] = ((landmarks[0][12].y - landmarks[0][9].y), (landmarks[0][12].x - landmarks[0][9].x))  # Middle tip - Middle MCP
    directions['ring'] = ((landmarks[0][16].y - landmarks[0][13].y), (landmarks[0][16].x - landmarks[0][13].x))  # Ring tip - Ring MCP
    directions['pinky'] = ((landmarks[0][20].y - landmarks[0][17].y), (landmarks[0][20].x - landmarks[0][17].x))  # Pinky tip - Pinky MCP
    
    return directions

def pinch_gesture(landmarks_1, t1, landmarks_2, t2):
    time_diff = 100
    """
    Detects a pinch gesture based on the distance between the thumb and index finger.
    
    Args:
        landmarks_1: List of landmarks from the first frame.
        t1: Timestamp of the first frame.
        landmarks_2: List of landmarks from the second frame.
        t2: Timestamp of the second frame.
        
    Returns:
        bool: True if pinch gesture is detected, False otherwise.
    """
    # Calculate the distance between the thumb and index finger in both frames
    distance_1 = ((landmarks_1[0][4].x - landmarks_1[0][8].x) ** 2 + (landmarks_1[0][4].y - landmarks_1[0][8].y) ** 2) ** 0.5
    distance_2 = ((landmarks_2[0][4].x - landmarks_2[0][8].x) ** 2 + (landmarks_2[0][4].y - landmarks_2[0][8].y) ** 2) ** 0.5

    pinch_threshold = 0.01  # Define a threshold for pinch detection

    pinch_location = (landmarks_2[0][4].x + landmarks_2[0][8].x) / 2, (landmarks_2[0][4].y + landmarks_2[0][8].y) / 2

    # Determine if a pinch gesture is detected
    if distance_2 < pinch_threshold < distance_1 and t2 - t1 < time_diff:
        return (True, pinch_location)

    return (False, None)

def swipe_gesture(landmarks_1,t1,landmarks_2,t2):
    time_diff = 100
    """
    Detects a swipe gesture based on the movement of the hand landmarks.
    
    Args:
        landmarks_1: List of landmarks from the first frame.
        t1: Timestamp of the first frame.
        landmarks_2: List of landmarks from the second frame.
        t2: Timestamp of the second frame.
        
    Returns:
        str: 'left' if swipe left, 'right' if swipe right, None otherwise.
    """
    # Calculate the average x position of the wrist (landmark #0) in both frames
    index_x_1 = landmarks_1[0][8].x
    index_x_2 = landmarks_2[0][8].x
    
    # Determine the direction of the swipe
    if index_x_2 < index_x_1 - 0.05 and t2 - t1 < time_diff:  # Threshold for left swipe
        return 'right'
    elif index_x_2 > index_x_1 + 0.05 and t2 - t1 < time_diff:  # Threshold for right swipe
        return 'left'
    
    return None

def minimize_gesture(landmarks_1,t1,landmarks_2,t2):
    time_diff = 100
    """
    Detects a minimize gesture based on the movement of the hand landmarks.
    
    Args:
        landmarks_1: List of landmarks from the first frame.
        t1: Timestamp of the first frame.
        landmarks_2: List of landmarks from the second frame.
        t2: Timestamp of the second frame.
        
    Returns:
        str: 'down' if minimize gesture detected, None otherwise.
    """

    directions_1 = finger_direction(landmarks_1)
    directions_2 = finger_direction(landmarks_2)

    index_direction_y_2 = directions_2['index'][0]
    middle_direction_y_2 = directions_2['middle'][0]
    ring_direction_y_2 = directions_2['ring'][0]
    pinky_direction_y_2 = directions_2['pinky'][0]

    index_direction_y_1 = directions_1['index'][0]
    middle_direction_y_1 = directions_1['middle'][0]
    ring_direction_y_1 = directions_1['ring'][0]
    pinky_direction_y_1 = directions_1['pinky'][0]

    # Determine if the hand moved downwards
    if (index_direction_y_2 > 0 > index_direction_y_1 and
        middle_direction_y_2 > 0 > middle_direction_y_1 and
        ring_direction_y_2 > 0 > ring_direction_y_1 and
        pinky_direction_y_2 > 0 > pinky_direction_y_1 and
        t2 - t1 < time_diff):
        return 'down'
    
    return None

def scroll_gesture(landmarks_1,t1,landmarks_2,t2):
    time_diff = 100
    """
    Detects a scroll gesture based on the movement of the hand landmarks.
    
    Args:
        landmarks_1: List of landmarks from the first frame.
        t1: Timestamp of the first frame.
        landmarks_2: List of landmarks from the second frame.
        t2: Timestamp of the second frame.
        
    Returns:
        str: 'up' if scroll up, 'down' if scroll down, None otherwise.
    """
    # Calculate the average y position of the wrist (landmark #0) in both frames
    index_tip_y_1 = landmarks_1[0][8].y
    index_tip_y_2 = landmarks_2[0][8].y
    
    
    # Determine the direction of the scroll
    if index_tip_y_2 < index_tip_y_1 - 0.05 and t2 - t1 < time_diff:  # Threshold for scroll up
        return 'up'
    elif index_tip_y_2 > index_tip_y_1 + 0.05 and t2 - t1 < time_diff:  # Threshold for scroll down
        return 'down'
    
    return None