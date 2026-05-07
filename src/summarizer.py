"""
Core summarization logic using MiMo API.
Supports three modes: summarize, keypoints, and Q&A.
"""

import os
from mimo_client import MiMoClient


# System prompts for each mode
PROMPTS = {
    "summarize": {
        "zh": (
            "你是一个专业的文档摘要助手。请对用户提供的文档进行简洁、准确的摘要，"
            "控制在200-300字以内，保留核心观点和重要信息，去除冗余内容。"
            "直接输出摘要内容，不需要额外说明。"
        ),
        "en": (
            "You are a professional document summarization assistant. "
            "Summarize the provided document in 150-200 words. "
            "Keep the core ideas and important information. "
            "Output only the summary without any preamble."
        ),
        "auto": (
            "You are a professional document summarization assistant. "
            "Detect the language of the document and respond in the same language. "
            "Summarize the document in 150-250 words, keeping core ideas and removing redundancy. "
            "Output only the summary."
        ),
    },
    "keypoints": {
        "zh": (
            "你是一个信息提取专家。请从用户提供的文档中提取3-7个最重要的关键点，"
            "以清晰的Markdown列表格式输出。每个关键点要简洁明了，一句话概括。"
        ),
        "en": (
            "You are an information extraction expert. "
            "Extract 3-7 key points from the provided document. "
            "Output as a clean Markdown bullet list. Each point should be concise (one sentence)."
        ),
        "auto": (
            "You are an information extraction expert. "
            "Detect the document language and respond in the same language. "
            "Extract 3-7 key points from the document as a Markdown bullet list. "
            "Each point should be concise and clear."
        ),
    },
    "qa": {
        "zh": (
            "你是一个文档问答助手。用户会提供一段文档和一个问题。"
            "请根据文档内容准确回答问题，如果文档中没有相关信息请如实说明。"
            "回答要简洁准确，基于文档内容。"
        ),
        "en": (
            "You are a document Q&A assistant. "
            "The user will provide a document followed by a question. "
            "Answer the question accurately based on the document content. "
            "If the document does not contain the answer, say so clearly."
        ),
        "auto": (
            "You are a document Q&A assistant. "
            "Detect the document language and respond in the same language. "
            "Answer the user's question based strictly on the document content. "
            "If the answer is not in the document, state that clearly."
        ),
    },
}


class DocumentSummarizer:
    """Main summarizer class that orchestrates MiMo API calls."""

    def __init__(self, api_key: str = None):
        self.client = MiMoClient(api_key=api_key)
        self.language = os.getenv("SUMMARY_LANGUAGE", "auto")

    def _get_system_prompt(self, mode: str, language: str = None) -> str:
        lang = language or self.language
        if lang not in ("zh", "en", "auto"):
            lang = "auto"
        return PROMPTS[mode][lang]

    def summarize(self, text: str, language: str = None, max_length: int = None) -> dict:
        """Generate a concise summary of the document."""
        if not text or not text.strip():
            return {"success": False, "error": "Document text cannot be empty."}

        system_prompt = self._get_system_prompt("summarize", language)
        if max_length:
            system_prompt += f" Limit the summary to approximately {max_length} words."

        result = self.client.chat(system_prompt=system_prompt, user_message=text)
        result["mode"] = "summarize"
        return result

    def extract_keypoints(self, text: str, language: str = None) -> dict:
        """Extract key points from the document."""
        if not text or not text.strip():
            return {"success": False, "error": "Document text cannot be empty."}

        system_prompt = self._get_system_prompt("keypoints", language)
        result = self.client.chat(system_prompt=system_prompt, user_message=text)
        result["mode"] = "keypoints"
        return result

    def answer_question(self, text: str, question: str, language: str = None) -> dict:
        """Answer a question based on the document content."""
        if not text or not text.strip():
            return {"success": False, "error": "Document text cannot be empty."}
        if not question or not question.strip():
            return {"success": False, "error": "Question cannot be empty."}

        system_prompt = self._get_system_prompt("qa", language)
        user_message = f"Document:\n\n{text}\n\n---\n\nQuestion: {question}"
        result = self.client.chat(system_prompt=system_prompt, user_message=user_message)
        result["mode"] = "qa"
        result["question"] = question
        return result

    def process(self, text: str, mode: str = "summarize", question: str = None,
                language: str = None, max_length: int = None) -> dict:
        """
        Unified processing method.

        Args:
            text: Document content
            mode: 'summarize', 'keypoints', or 'qa'
            question: Required for 'qa' mode
            language: 'auto', 'zh', or 'en'
            max_length: Max summary length (summarize mode only)
        """
        if mode == "summarize":
            return self.summarize(text, language=language, max_length=max_length)
        elif mode == "keypoints":
            return self.extract_keypoints(text, language=language)
        elif mode == "qa":
            return self.answer_question(text, question or "", language=language)
        else:
            return {"success": False, "error": f"Unknown mode: {mode}. Use 'summarize', 'keypoints', or 'qa'."}
