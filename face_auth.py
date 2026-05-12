import cv2
import numpy as np
from deepface import DeepFace

class FaceAuthenticator:
    def __init__(self):
        # We will use "opencv" (Haar Cascades) or "ssd" for detection.
        # "opencv" is the fastest CPU option that comes pre-installed.
        self.detector_backend = "opencv"
        
        # Keep SFace for recognition (fast & accurate)
        self.recognition_model = "SFace"

    def detect_and_crop(self, frame):
        """
        Uses DeepFace's internal wrappers to detect faces.
        Returns: cropped_face (numpy array) or None
        """
        try:
            # DeepFace.extract_faces returns a list of detected face objects
            # enforce_detection=False prevents crashing if no face is found
            detections = DeepFace.extract_faces(
                img_path=frame,
                detector_backend=self.detector_backend,
                enforce_detection=False,
                align=True
            )
        except:
            return None

        # If no face is found, DeepFace sometimes returns the whole image
        # with high confidence, so we double check.
        if not detections:
            return None

        # Get the first face
        face_obj = detections[0]
        
        # DeepFace extract_faces returns the face already cropped and aligned!
        # The 'face' key contains the image array.
        face_img = face_obj['face']
        
        # DeepFace returns normalized floats (0-1). convert back to 0-255 for standard CV2 usage
        if face_img.max() <= 1:
            face_img = (face_img * 255).astype(np.uint8)
            
        # Convert RGB to BGR (DeepFace uses RGB, OpenCV uses BGR)
        face_img = cv2.cvtColor(face_img, cv2.COLOR_RGB2BGR)

        return face_img

    def generate_embedding(self, image_path_or_array):
        """
        Converts a face image into a numerical list (embedding).
        """
        try:
            # We use enforce_detection=False because we already cropped it above.
            embeddings = DeepFace.represent(
                img_path=image_path_or_array,
                model_name=self.recognition_model,
                enforce_detection=False,
                detector_backend="skip" 
            )
            return embeddings[0]["embedding"]
        except Exception as e:
            print(f"Error generating embedding: {e}")
            return None

    def verify_match(self, live_embedding, stored_embedding, threshold=0.6):
        """
        Compares two embeddings using Cosine Similarity.
        """
        if live_embedding is None or stored_embedding is None:
            return False

        a = np.array(live_embedding)
        b = np.array(stored_embedding)
        
        dot_product = np.dot(a, b)
        norm_a = np.linalg.norm(a)
        norm_b = np.linalg.norm(b)
        
        cosine_distance = 1 - (dot_product / (norm_a * norm_b))
        
        print(f"Distance: {cosine_distance:.4f} (Threshold: {threshold})")
        return cosine_distance < threshold