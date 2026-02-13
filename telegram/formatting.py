import re
import html

def format_post_for_telegram(post: str) -> str:
    """
    Convert AI-generated post to Telegram-safe HTML.
    - Convert ```[lang] ... ``` blocks to <pre><code>...</code></pre>
    - Escape HTML inside code blocks
    - Convert **bold** -> <b>bold</b>
    - Convert *italic* -> <i>italic</i>
    """
    # --- Step 1: Convert code blocks ---
    code_pattern = re.compile(r"```(?:\w+)?\s*(.*?)```", re.DOTALL)

    def code_replacer(match):
        code_content = match.group(1)
        code_content = html.escape(code_content)  # escape <, >, &
        return f"<pre><code>{code_content}</code></pre>"

    formatted_post = code_pattern.sub(code_replacer, post)

    # --- Step 2: Convert bold ---
    formatted_post = re.sub(r"\*\*(.*?)\*\*", r"<b>\1</b>", formatted_post)

    # --- Step 3: Convert italics ---
    # Only single * surrounding, avoid conflicts with **
    formatted_post = re.sub(r"(?<!\*)\*(?!\*)(.*?)\*(?<!\*)", r"<i>\1</i>", formatted_post)

    # --- Optional: Handle underline or others if needed ---

    return formatted_post