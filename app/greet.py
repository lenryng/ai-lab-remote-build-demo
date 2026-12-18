"""Minimal synthetic greeting library for UE-03 GitHub Actions demonstration."""

from __future__ import annotations


def greet(name: str) -> str:
    cleaned = (name or "").strip() or "world"
    if len(cleaned) > 64:
        raise ValueError("name too long")
    return f"Hello, {cleaned}!"
