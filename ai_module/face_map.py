# ai_module/face_map.py

def match_face(input_img_path, reference_img_path="static/images/ananya.jpg"):
    """
    This mock version simulates face matching without using DeepFace or TensorFlow.
    Useful during development when libraries aren't installed or compatible.
    """
    
    # Log mock behavior (optional for debugging)
    print(f"[Mock] Comparing {input_img_path} with {reference_img_path}")

    # You can return different messages based on conditions or always match
    return "✅ Face matched! (Mock result)"
