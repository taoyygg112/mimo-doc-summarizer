"""
Command-line interface for MiMo Doc Summarizer.
Usage: python cli.py --file document.txt --mode summarize
"""

import argparse
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from summarizer import DocumentSummarizer
from dotenv import load_dotenv

load_dotenv()


def main():
    parser = argparse.ArgumentParser(
        description="MiMo Doc Summarizer — AI-powered document processing CLI",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python cli.py --file doc.txt --mode summarize
  python cli.py --file doc.txt --mode keypoints
  python cli.py --file doc.txt --mode qa --question "What are the conclusions?"
  python cli.py --text "Your text here" --mode summarize --language zh
        """,
    )

    input_group = parser.add_mutually_exclusive_group(required=True)
    input_group.add_argument("--file", "-f", help="Path to input document (.txt or .md)")
    input_group.add_argument("--text", "-t", help="Direct text input")

    parser.add_argument(
        "--mode", "-m",
        choices=["summarize", "keypoints", "qa"],
        default="summarize",
        help="Processing mode (default: summarize)",
    )
    parser.add_argument("--question", "-q", help="Question to answer (required for --mode qa)")
    parser.add_argument(
        "--language", "-l",
        choices=["auto", "zh", "en"],
        default="auto",
        help="Output language (default: auto)",
    )
    parser.add_argument(
        "--max-length", type=int, default=None,
        help="Maximum summary length in words",
    )
    parser.add_argument("--api-key", help="MiMo API key (overrides MIMO_API_KEY env var)")

    args = parser.parse_args()

    # Validate QA mode
    if args.mode == "qa" and not args.question:
        parser.error("--question is required when --mode is 'qa'")

    # Load document
    if args.file:
        try:
            with open(args.file, "r", encoding="utf-8") as f:
                text = f.read()
        except FileNotFoundError:
            print(f"Error: File not found: {args.file}", file=sys.stderr)
            sys.exit(1)
        except Exception as e:
            print(f"Error reading file: {e}", file=sys.stderr)
            sys.exit(1)
    else:
        text = args.text

    # Initialize summarizer
    try:
        summarizer = DocumentSummarizer(api_key=args.api_key)
    except ValueError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)

    # Process
    print(f"Processing with MiMo API (mode: {args.mode})...\n")

    result = summarizer.process(
        text=text,
        mode=args.mode,
        question=args.question,
        language=args.language,
        max_length=args.max_length,
    )

    if result["success"]:
        mode_labels = {"summarize": "Summary", "keypoints": "Key Points", "qa": "Answer"}
        print(f"=== {mode_labels.get(args.mode, 'Result')} ===\n")
        print(result["content"])
        print(f"\n--- Model: {result['model']} | Tokens used: {result['tokens_used']} ---")
    else:
        print(f"Error: {result.get('error', 'Unknown error')}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
