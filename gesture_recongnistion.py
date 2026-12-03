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
    # Calculate the average y position of the wrist (landmark #0) in both frames
    index_tip_y_1 = landmarks_1[0][8].y
    index_tip_y_2 = landmarks_2[0][8].y

    index_knuckle_y_1 = landmarks_1[0][6].y
    index_knuckle_y_2 = landmarks_2[0][6].y

    middle_tip_y_1 = landmarks_1[0][12].y
    middle_tip_y_2 = landmarks_2[0][12].y

    middle_knuckle_y_1 = landmarks_1[0][10].y
    middle_knuckle_y_2 = landmarks_2[0][10].y

    ring_tip_y_1 = landmarks_1[0][16].y
    ring_tip_y_2 = landmarks_2[0][16].y

    ring_knuckle_y_1 = landmarks_1[0][14].y
    ring_knuckle_y_2 = landmarks_2[0][14].y

    pinky_tip_y_1 = landmarks_1[0][20].y
    pinky_tip_y_2 = landmarks_2[0][20].y

    pinky_knuckle_y_1 = landmarks_1[0][18].y
    pinky_knuckle_y_2 = landmarks_2[0][18].y

    index_direction_y_2 = index_tip_y_2 - index_knuckle_y_2
    middle_direction_y_2 = middle_tip_y_2 - middle_knuckle_y_2
    ring_direction_y_2 = ring_tip_y_2 - ring_knuckle_y_2
    pinky_direction_y_2 = pinky_tip_y_2 - pinky_knuckle_y_2

    index_direction_y_1 = index_tip_y_1 - index_knuckle_y_1
    middle_direction_y_1 = middle_tip_y_1 - middle_knuckle_y_1
    ring_direction_y_1 = ring_tip_y_1 - ring_knuckle_y_1
    pinky_direction_y_1 = pinky_tip_y_1 - pinky_knuckle_y_1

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