"""Flask application for emotion detection."""

from flask import Flask, render_template, request

from EmotionDetection import emotion_detector

app = Flask(__name__)

@app.route("/emotionDetector")

def emotion_detection():

    """Analyze text and return emotion detection results."""

    text = request.args.get("textToAnalyze", "")

    if not text.strip():

        return "Invalid text! Please try again!"

    result = emotion_detector(text)

    if result["dominant_emotion"] is None:

        return "Invalid text! Please try again!"

    return (

        f"For the given statement, the system response is "

        f"'anger': {result['anger']}, "

        f"'disgust': {result['disgust']}, "

        f"'fear': {result['fear']}, "

        f"'joy': {result['joy']} and "

        f"'sadness': {result['sadness']}. "

        f"The dominant emotion is {result['dominant_emotion']}."

    )

@app.route("/")

def render_index_page():

    """Render the application's home page."""

    return render_template("index.html")

if __name__ == "__main__":

    app.run(host="0.0.0.0", port=5000)
