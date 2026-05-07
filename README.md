# 📄 MiMo Doc Summarizer

> A smart document summarization tool powered by **Xiaomi MiMo API** — paste any text or upload a document and get an instant AI-generated summary, key points extraction, and Q&A.

![Python](https://img.shields.io/badge/Python-3.9+-blue?logo=python)
![License](https://img.shields.io/badge/License-MIT-green)
![MiMo API](https://img.shields.io/badge/Powered%20by-MiMo%20API-orange)

---

## ✨ Features

- **📝 Smart Summarization** — Condenses long documents into concise summaries
- **🔑 Key Points Extraction** — Automatically identifies and lists the most important points
- **❓ Document Q&A** — Ask questions about your document and get accurate answers
- **🌐 Web Interface** — Clean, responsive web UI built with pure HTML/CSS/JS
- **🔌 REST API** — Exposes a simple API endpoint for integration with other tools
- **📂 Multi-format Support** — Plain text, Markdown, and `.txt` file uploads

---

## 🚀 Quick Start

### Prerequisites

- Python 3.9+
- A [Xiaomi MiMo API](https://platform.xiaomimimo.com) key

### Installation

```bash
git clone https://github.com/YOUR_USERNAME/mimo-doc-summarizer.git
cd mimo-doc-summarizer
pip install -r requirements.txt
```

### Configuration

```bash
# Set your MiMo API key
export MIMO_API_KEY="your_api_key_here"

# Or create a .env file
echo "MIMO_API_KEY=your_api_key_here" > .env
```

### Run

```bash
python src/app.py
```

Then open your browser at `http://localhost:5000`

---

## 🖥️ Usage

### Web Interface

1. Open the web app in your browser
2. Paste text or upload a `.txt` / `.md` file
3. Choose the operation: **Summarize**, **Extract Key Points**, or **Ask a Question**
4. Click **Submit** and get your AI-powered result instantly

### Command Line

```bash
# Summarize a file
python src/cli.py --file examples/sample.txt --mode summarize

# Extract key points
python src/cli.py --file examples/sample.txt --mode keypoints

# Ask a question about a document
python src/cli.py --file examples/sample.txt --mode qa --question "What are the main conclusions?"
```

### REST API

```bash
# POST /api/summarize
curl -X POST http://localhost:5000/api/summarize \
  -H "Content-Type: application/json" \
  -d '{"text": "Your long document text here...", "mode": "summarize"}'
```

**Response:**
```json
{
  "success": true,
  "mode": "summarize",
  "result": "This document discusses...",
  "tokens_used": 1240,
  "model": "MiMo-7B-RL"
}
```

---

## 📁 Project Structure

```
mimo-doc-summarizer/
├── src/
│   ├── app.py          # Flask web server + REST API
│   ├── mimo_client.py  # MiMo API client wrapper
│   ├── summarizer.py   # Core summarization logic
│   ├── cli.py          # Command-line interface
│   └── templates/
│       └── index.html  # Web UI
├── examples/
│   ├── sample.txt      # Example document
│   └── demo.py         # Quick demo script
├── requirements.txt
├── .env.example
└── README.md
```

---

## 🔧 Configuration Options

| Variable | Default | Description |
|---|---|---|
| `MIMO_API_KEY` | *(required)* | Your MiMo API key |
| `MIMO_MODEL` | `MiMo-7B-RL` | Model to use |
| `MAX_TOKENS` | `2048` | Max tokens for response |
| `PORT` | `5000` | Web server port |
| `SUMMARY_LANGUAGE` | `auto` | Output language (auto/zh/en) |

---

## 📊 API Reference

### `POST /api/summarize`

| Field | Type | Required | Description |
|---|---|---|---|
| `text` | string | ✅ | The document text to process |
| `mode` | string | ✅ | `summarize` / `keypoints` / `qa` |
| `question` | string | ❌ | Required when mode is `qa` |
| `language` | string | ❌ | `auto` / `zh` / `en` |
| `max_length` | int | ❌ | Max summary length (default: 300) |

---

## 🧪 Example

**Input:**
```
Artificial intelligence (AI) is transforming industries worldwide...
[1200 word article]
```

**Output (summarize mode):**
```
AI is reshaping global industries by automating tasks, enhancing 
decision-making, and driving innovation in healthcare, finance, and 
manufacturing. Key challenges include data privacy, algorithmic bias, 
and workforce displacement. Experts recommend balanced regulation 
and investment in AI literacy to maximize benefits while mitigating risks.
```

---

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the project
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

## 📜 License

This project is licensed under the MIT License — see the [LICENSE](LICENSE) file for details.

---

## 🙏 Acknowledgments

- [Xiaomi MiMo](https://platform.xiaomimimo.com) for providing the powerful language model API
- Built as part of the **MiMo Orbit 百万亿 Token 创造者激励计划**
