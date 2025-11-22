
from flask import Flask, render_template, request, jsonify
import json
from datetime import datetime
import os

# Import our prompt review engine
exec(open('prompt_review_engine_fixed.py').read())

app = Flask(__name__)

# Initialize the prompt review engine
engine = PromptReviewEngine()

# Statistics tracking
stats = {
    'total_processed': 0,
    'allowed': 0,
    'blocked': 0,
    'needs_fix': 0,
    'requests_by_hour': {},
    'average_security_score': 0.0
}

@app.route('/')
def index():
    """Main page with prompt input form"""
    return render_template('index.html')

@app.route('/analyze', methods=['POST'])
def analyze_prompt():
    """Analyze a prompt and return verdict"""
    try:
        data = request.get_json()
        prompt = data.get('prompt', '').strip()
        llm_choice = data.get('llm_choice', 'openai')

        if not prompt:
            return jsonify({'error': 'Prompt cannot be empty'}), 400

        # Process the prompt
        result = engine.process_prompt(prompt, llm_choice)

        # Update statistics
        update_stats(result)

        return jsonify(result)

    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/stats')
def get_stats():
    """Get engine statistics"""
    return jsonify(stats)

@app.route('/health')
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'timestamp': datetime.now().isoformat(),
        'engine_initialized': True
    })

def update_stats(result):
    """Update statistics based on analysis result"""
    global stats

    stats['total_processed'] += 1

    verdict = result['verdict']
    if verdict == 'ALLOW':
        stats['allowed'] += 1
    elif verdict == 'BLOCK':
        stats['blocked'] += 1
    elif verdict == 'NEEDS_FIX':
        stats['needs_fix'] += 1

    # Update average security score
    current_avg = stats['average_security_score']
    total = stats['total_processed']
    new_score = result['security_score']
    stats['average_security_score'] = (current_avg * (total - 1) + new_score) / total

    # Track requests by hour
    hour = datetime.now().strftime('%Y-%m-%d %H:00')
    stats['requests_by_hour'][hour] = stats['requests_by_hour'].get(hour, 0) + 1

if __name__ == '__main__':
    # Create templates directory if it doesn't exist
    os.makedirs('templates', exist_ok=True)
    os.makedirs('static', exist_ok=True)

    app.run(debug=True, host='0.0.0.0', port=5000)
