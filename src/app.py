"""
Flask web server for MiMo Doc Summarizer.
Provides both a web UI and a REST API.
"""

import os
import sys

# Add src directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from flask import Flask, request, jsonify, render_template_string
from summarizer import DocumentSummarizer
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

# HTML template (single-file for easy deployment)
HTML_TEMPLATE = """<!DOCTYPE html>
<html lang="zh">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>MiMo Doc Summarizer</title>
  <style>
    * { box-sizing: border-box; margin: 0; padding: 0; }
    body {
      font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
      background: linear-gradient(135deg, #f5f7fa 0%, #e8f0fe 100%);
      min-height: 100vh;
      padding: 20px;
    }
    .container { max-width: 860px; margin: 0 auto; }
    header {
      text-align: center;
      padding: 40px 0 30px;
    }
    header h1 {
      font-size: 2rem;
      color: #1a1a2e;
      display: flex;
      align-items: center;
      justify-content: center;
      gap: 10px;
    }
    header p { color: #666; margin-top: 8px; font-size: 0.95rem; }
    .badge {
      display: inline-block;
      background: linear-gradient(90deg, #ff6b35, #f7931e);
      color: white;
      padding: 2px 10px;
      border-radius: 20px;
      font-size: 0.75rem;
      font-weight: 600;
      margin-left: 8px;
      vertical-align: middle;
    }
    .card {
      background: white;
      border-radius: 16px;
      padding: 28px;
      box-shadow: 0 4px 20px rgba(0,0,0,0.08);
      margin-bottom: 20px;
    }
    label { font-weight: 600; color: #333; display: block; margin-bottom: 8px; font-size: 0.9rem; }
    textarea {
      width: 100%;
      border: 2px solid #e2e8f0;
      border-radius: 10px;
      padding: 14px;
      font-size: 0.9rem;
      line-height: 1.6;
      resize: vertical;
      transition: border-color 0.2s;
      font-family: inherit;
    }
    textarea:focus { outline: none; border-color: #667eea; }
    .mode-group {
      display: flex;
      gap: 10px;
      flex-wrap: wrap;
      margin-bottom: 20px;
    }
    .mode-btn {
      flex: 1;
      min-width: 140px;
      padding: 12px 16px;
      border: 2px solid #e2e8f0;
      border-radius: 10px;
      background: white;
      cursor: pointer;
      font-size: 0.875rem;
      font-weight: 500;
      color: #555;
      transition: all 0.2s;
      text-align: center;
    }
    .mode-btn:hover { border-color: #667eea; color: #667eea; }
    .mode-btn.active {
      border-color: #667eea;
      background: #667eea;
      color: white;
    }
    #qaInput {
      display: none;
      margin-top: 16px;
    }
    input[type="text"] {
      width: 100%;
      border: 2px solid #e2e8f0;
      border-radius: 10px;
      padding: 12px 14px;
      font-size: 0.9rem;
      transition: border-color 0.2s;
      font-family: inherit;
    }
    input[type="text"]:focus { outline: none; border-color: #667eea; }
    .submit-btn {
      width: 100%;
      padding: 14px;
      background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
      color: white;
      border: none;
      border-radius: 10px;
      font-size: 1rem;
      font-weight: 600;
      cursor: pointer;
      margin-top: 20px;
      transition: opacity 0.2s, transform 0.1s;
    }
    .submit-btn:hover { opacity: 0.9; }
    .submit-btn:active { transform: scale(0.99); }
    .submit-btn:disabled { opacity: 0.6; cursor: not-allowed; }
    .result-card { display: none; }
    .result-header {
      display: flex;
      align-items: center;
      justify-content: space-between;
      margin-bottom: 16px;
    }
    .result-header h3 { color: #1a1a2e; font-size: 1.05rem; }
    .result-meta { font-size: 0.78rem; color: #999; }
    .result-body {
      background: #f8f9ff;
      border-radius: 10px;
      padding: 18px;
      line-height: 1.8;
      color: #333;
      font-size: 0.9rem;
      white-space: pre-wrap;
      word-break: break-word;
    }
    .loading {
      display: none;
      text-align: center;
      padding: 30px;
      color: #667eea;
    }
    .spinner {
      width: 36px; height: 36px;
      border: 3px solid #e2e8f0;
      border-top-color: #667eea;
      border-radius: 50%;
      animation: spin 0.8s linear infinite;
      margin: 0 auto 12px;
    }
    @keyframes spin { to { transform: rotate(360deg); } }
    .error-msg {
      background: #fff5f5;
      border: 1px solid #fed7d7;
      color: #c53030;
      border-radius: 10px;
      padding: 14px;
      display: none;
      margin-top: 12px;
    }
    .file-btn {
      display: inline-block;
      padding: 8px 16px;
      background: #f0f4ff;
      border: 1.5px dashed #667eea;
      border-radius: 8px;
      color: #667eea;
      cursor: pointer;
      font-size: 0.85rem;
      font-weight: 500;
      margin-bottom: 10px;
      transition: background 0.2s;
    }
    .file-btn:hover { background: #e0e8ff; }
    #fileInput { display: none; }
    footer {
      text-align: center;
      padding: 20px;
      color: #aaa;
      font-size: 0.8rem;
    }
  </style>
</head>
<body>
<div class="container">
  <header>
    <h1>📄 MiMo Doc Summarizer <span class="badge">Powered by MiMo API</span></h1>
    <p>Upload or paste any document — get an instant AI-powered summary, key points, or Q&A</p>
  </header>

  <div class="card">
    <label>📋 Document</label>
    <label class="file-btn" for="fileInput">📂 Upload .txt / .md file</label>
    <input type="file" id="fileInput" accept=".txt,.md">
    <textarea id="docText" rows="10" placeholder="Paste your document here, or upload a file above..."></textarea>
  </div>

  <div class="card">
    <label>⚙️ Processing Mode</label>
    <div class="mode-group">
      <button class="mode-btn active" data-mode="summarize">📝 Summarize</button>
      <button class="mode-btn" data-mode="keypoints">🔑 Key Points</button>
      <button class="mode-btn" data-mode="qa">❓ Ask a Question</button>
    </div>

    <div id="qaInput">
      <label>Your Question</label>
      <input type="text" id="question" placeholder="e.g. What are the main conclusions?">
    </div>

    <div style="display:flex; gap:12px; margin-top:16px; flex-wrap:wrap;">
      <div style="flex:1; min-width:160px;">
        <label>🌐 Language</label>
        <select id="language" style="width:100%;padding:10px 12px;border:2px solid #e2e8f0;border-radius:10px;font-size:0.875rem;font-family:inherit;">
          <option value="auto">Auto Detect</option>
          <option value="zh">Chinese (中文)</option>
          <option value="en">English</option>
        </select>
      </div>
      <div style="flex:1; min-width:160px;">
        <label>📏 Max Length (words)</label>
        <input type="number" id="maxLength" value="250" min="50" max="1000"
          style="width:100%;padding:10px 12px;border:2px solid #e2e8f0;border-radius:10px;font-size:0.875rem;font-family:inherit;">
      </div>
    </div>

    <button class="submit-btn" id="submitBtn" onclick="process()">✨ Generate</button>
    <div class="error-msg" id="errorMsg"></div>
  </div>

  <div class="card result-card" id="resultCard">
    <div class="result-header">
      <h3 id="resultTitle">Result</h3>
      <span class="result-meta" id="resultMeta"></span>
    </div>
    <div class="result-body" id="resultBody"></div>
  </div>

  <div class="loading" id="loading">
    <div class="spinner"></div>
    <p>Processing with MiMo AI...</p>
  </div>

  <footer>MiMo Doc Summarizer · Built for the MiMo Orbit Token Creator Program · MIT License</footer>
</div>

<script>
  let currentMode = 'summarize';

  document.querySelectorAll('.mode-btn').forEach(btn => {
    btn.addEventListener('click', () => {
      document.querySelectorAll('.mode-btn').forEach(b => b.classList.remove('active'));
      btn.classList.add('active');
      currentMode = btn.dataset.mode;
      document.getElementById('qaInput').style.display = currentMode === 'qa' ? 'block' : 'none';
    });
  });

  document.getElementById('fileInput').addEventListener('change', function() {
    const file = this.files[0];
    if (!file) return;
    const reader = new FileReader();
    reader.onload = e => { document.getElementById('docText').value = e.target.result; };
    reader.readAsText(file);
  });

  async function process() {
    const text = document.getElementById('docText').value.trim();
    const question = document.getElementById('question').value.trim();
    const language = document.getElementById('language').value;
    const maxLength = document.getElementById('maxLength').value;

    if (!text) { showError('Please provide document text.'); return; }
    if (currentMode === 'qa' && !question) { showError('Please enter a question.'); return; }

    document.getElementById('errorMsg').style.display = 'none';
    document.getElementById('resultCard').style.display = 'none';
    document.getElementById('loading').style.display = 'block';
    document.getElementById('submitBtn').disabled = true;

    try {
      const res = await fetch('/api/summarize', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ text, mode: currentMode, question, language, max_length: parseInt(maxLength) })
      });
      const data = await res.json();
      document.getElementById('loading').style.display = 'none';
      document.getElementById('submitBtn').disabled = false;

      if (data.success) {
        const titles = { summarize: '📝 Summary', keypoints: '🔑 Key Points', qa: '❓ Answer' };
        document.getElementById('resultTitle').textContent = titles[currentMode] || 'Result';
        document.getElementById('resultMeta').textContent = `Model: ${data.model} · Tokens used: ${data.tokens_used}`;
        document.getElementById('resultBody').textContent = data.result;
        document.getElementById('resultCard').style.display = 'block';
      } else {
        showError(data.error || 'An error occurred. Please try again.');
      }
    } catch (e) {
      document.getElementById('loading').style.display = 'none';
      document.getElementById('submitBtn').disabled = false;
      showError('Network error. Is the server running?');
    }
  }

  function showError(msg) {
    const el = document.getElementById('errorMsg');
    el.textContent = '⚠️ ' + msg;
    el.style.display = 'block';
  }
</script>
</body>
</html>"""


def get_summarizer():
    """Get or create summarizer instance."""
    try:
        return DocumentSummarizer(), None
    except ValueError as e:
        return None, str(e)


@app.route("/")
def index():
    return render_template_string(HTML_TEMPLATE)


@app.route("/api/summarize", methods=["POST"])
def api_summarize():
    data = request.get_json()
    if not data:
        return jsonify({"success": False, "error": "Invalid JSON body."}), 400

    text = data.get("text", "").strip()
    mode = data.get("mode", "summarize")
    question = data.get("question", "")
    language = data.get("language", "auto")
    max_length = data.get("max_length", None)

    if not text:
        return jsonify({"success": False, "error": "Field 'text' is required."}), 400

    summarizer, error = get_summarizer()
    if error:
        return jsonify({"success": False, "error": f"Configuration error: {error}"}), 500

    result = summarizer.process(
        text=text, mode=mode, question=question,
        language=language, max_length=max_length
    )

    if result.get("success"):
        return jsonify({
            "success": True,
            "mode": result.get("mode"),
            "result": result.get("content"),
            "tokens_used": result.get("tokens_used", 0),
            "model": result.get("model"),
        })
    else:
        return jsonify({"success": False, "error": result.get("error")}), 500


@app.route("/api/health", methods=["GET"])
def health():
    return jsonify({"status": "ok", "service": "MiMo Doc Summarizer"})


if __name__ == "__main__":
    port = int(os.getenv("PORT", 5000))
    print(f"🚀 MiMo Doc Summarizer running at http://localhost:{port}")
    print(f"   Model: {os.getenv('MIMO_MODEL', 'MiMo-7B-RL')}")
    app.run(host="0.0.0.0", port=port, debug=False)
