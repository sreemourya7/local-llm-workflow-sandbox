import re
from typing import List


STOPWORDS = {
    "what",
    "is",
    "the",
    "are",
    "a",
    "an",
    "of",
    "for",
    "to",
    "in",
    "on",
    "and",
    "or",
    "if",
    "there",
    "any",
    "does",
    "do",
    "we",
    "you",
    "your",
    "their",
    "instructor",
}


def normalize_text(text: str) -> str:
    text = text.strip()
    text = re.sub(r"\s+", " ", text)
    return text


def keyword_overlap_score(question: str, text: str) -> int:
    q_words = {
        word for word in re.findall(r"\w+", question.lower()) if word not in STOPWORDS
    }
    t_words = {
        word for word in re.findall(r"\w+", text.lower()) if word not in STOPWORDS
    }
    return len(q_words & t_words)


def format_citation(source: str, page: int) -> str:
    return f"{source} p.{page}"


def join_evidence(lines: List[str]) -> str:
    cleaned = [normalize_text(line) for line in lines if line and line.strip()]
    return " ".join(cleaned)
