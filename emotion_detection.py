
import requests

def emotion_detector(text_to_analyze):
    url = 'https://sn-watson-emotion.labs.skills.network/v1/watson.runtime.nlp.v1/NlpService/EmotionPredict'

    headers = {
        "grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"
    }

    input_json = {
        "raw_document": {
            "text": text_to_analyze
        }
    }

    response = requests.post(
        url,
        headers=headers,
        json=input_json
    )

    result = response.json()
    emotions = result['emotionPredictions'][0]['emotion']

    dominant_emotion = max(emotions, key=emotions.get)

    emotions['dominant_emotion'] = dominant_emotion

    return emotions

import unittest
from EmotionDetection.emotion_detection import emotion_detector


class TestEmotionDetector(unittest.TestCase):

    def test_joy(self):
        response = emotion_detector("I am glad this happened")
        self.assertEqual(response['dominant_emotion'], 'joy')

    def test_anger(self):
        response = emotion_detector("I am really mad about this")
        self.assertEqual(response['dominant_emotion'], 'anger')

    def test_disgust(self):
        response = emotion_detector("I feel disgusted just hearing about this")
        self.assertEqual(response['dominant_emotion'], 'disgust')

    def test_sadness(self):
        response = emotion_detector("I am so sad about this")
        self.assertEqual(response['dominant_emotion'], 'sadness')

    def test_fear(self):
        response = emotion_detector("I am really afraid that this will happen")
        self.assertEqual(response['dominant_emotion'], 'fear')


if __name__ == '__main__':
    unittest.main()

cat > test_emotion_detection.py <<'EOF'
import unittest
from EmotionDetection.emotion_detection import emotion_detector


class TestEmotionDetector(unittest.TestCase):

    def test_joy(self):
        response = emotion_detector("I am glad this happened")
        self.assertEqual(response['dominant_emotion'], 'joy')

    def test_anger(self):
        response = emotion_detector("I am really mad about this")
        self.assertEqual(response['dominant_emotion'], 'anger')

    def test_disgust(self):
        response = emotion_detector("I feel disgusted just hearing about this")
        self.assertEqual(response['dominant_emotion'], 'disgust')

    def test_sadness(self):
        response = emotion_detector("I am so sad about this")
        self.assertEqual(response['dominant_emotion'], 'sadness')

    def test_fear(self):
        response = emotion_detector("I am really afraid that this will happen")
        self.assertEqual(response['dominant_emotion'], 'fear')


if __name__ == '__main__':
    unittest.main()
EOF
