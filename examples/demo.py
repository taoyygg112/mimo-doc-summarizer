"""
Quick demo script — shows how to use MiMo Doc Summarizer programmatically.
Make sure MIMO_API_KEY is set before running.
"""

import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src"))

from summarizer import DocumentSummarizer


def main():
    # Load example document
    sample_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "sample.txt")
    with open(sample_path, "r", encoding="utf-8") as f:
        document = f.read()

    summarizer = DocumentSummarizer()

    print("=" * 60)
    print("MiMo Doc Summarizer — Demo")
    print("=" * 60)

    # 1. Summarize
    print("\n[1] SUMMARIZE\n")
    result = summarizer.summarize(document, language="en")
    if result["success"]:
        print(result["content"])
        print(f"\nTokens used: {result['tokens_used']}")
    else:
        print(f"Error: {result['error']}")

    # 2. Key Points
    print("\n" + "=" * 60)
    print("\n[2] KEY POINTS\n")
    result = summarizer.extract_keypoints(document, language="en")
    if result["success"]:
        print(result["content"])
    else:
        print(f"Error: {result['error']}")

    # 3. Q&A
    print("\n" + "=" * 60)
    print("\n[3] Q&A\n")
    result = summarizer.answer_question(
        document,
        question="What policy approaches have governments taken to regulate AI?",
        language="en",
    )
    if result["success"]:
        print(f"Q: {result['question']}")
        print(f"A: {result['content']}")
    else:
        print(f"Error: {result['error']}")


if __name__ == "__main__":
    main()
