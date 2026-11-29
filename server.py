from flask import Flask, request, render_template
from EmotionDetection.emotion_detection import emotion_detector

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/emotionDetector', methods=['POST', 'GET'])
def emotion_detector_route():
    text_to_analyze = request.form.get('textToAnalyze') or request.args.get('textToAnalyze')
    
    if not text_to_analyze and request.is_json:
        text_to_analyze = request.json.get('textToAnalyze')

    result = emotion_detector(text_to_analyze)

    if result['dominant_emotion'] is None:
        return "Invalid text! Please try again!"
    
    response_text = (f"For the given statement, the system response is "
                     f"'anger': {result['anger']}, 'disgust': {result['disgust']}, "
                     f"'fear': {result['fear']}, 'joy': {result['joy']} and "
                     f"'sadness': {result['sadness']}. The dominant emotion is {result['dominant_emotion']}.")
    
    return response_text

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)