import unittest
from unittest.mock import Mock, patch
from EmotionDetection.emotion_detection import emotion_detector
from server import app

class TestEmotionDetector(unittest.TestCase):

    @patch('EmotionDetection.emotion_detection.requests.post')
    def test_blank_input_returns_none_values_for_bad_request(self, mock_post):
        mock_post.return_value = Mock(status_code=400)

        result = emotion_detector("")

        self.assertEqual(result, {
            'anger': None,
            'disgust': None,
            'fear': None,
            'joy': None,
            'sadness': None,
            'dominant_emotion': None
        })

    @patch('server.emotion_detector')
    def test_route_returns_invalid_text_message_when_emotion_is_none(self, mock_detector):
        mock_detector.return_value = {'dominant_emotion': None}

        with app.test_client() as client:
            response = client.post('/emotionDetector', data={'textToAnalyze': ''})

        self.assertEqual(response.get_data(as_text=True), 'Invalid text! Please try again!')
    
    def test_joy(self):
        result = emotion_detector("I am glad this happened")
        self.assertEqual(result['dominant_emotion'], 'joy')

    def test_anger(self):
        result = emotion_detector("I am really mad about this")
        self.assertEqual(result['dominant_emotion'], 'anger')

    def test_disgust(self):
        result = emotion_detector("I feel disgusted just hearing about this")
        self.assertEqual(result['dominant_emotion'], 'disgust')

    def test_sadness(self):
        result = emotion_detector("I am so sad about this")
        self.assertEqual(result['dominant_emotion'], 'sadness')

    def test_fear(self):
        result = emotion_detector("I am really afraid that this will happen")
        self.assertEqual(result['dominant_emotion'], 'fear')

if __name__ == '__main__':
    unittest.main()