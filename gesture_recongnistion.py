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