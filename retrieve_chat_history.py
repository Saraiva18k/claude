"""
Retrieve chat history from Claude sessions using the Claude Agent SDK.
"""

from claude_agent_sdk import list_sessions, get_session_messages


def retrieve_chat_history(session_id: str = None, limit: int = 20) -> None:
    """
    Retrieve and display chat history from Claude sessions.

    Args:
        session_id: Specific session ID to retrieve. If None, lists all sessions.
        limit: Maximum number of sessions/messages to retrieve.
    """
    sessions = list_sessions()

    if not sessions:
        print("No sessions found.")
        return

    print(f"Found {len(sessions)} session(s).\n")

    if session_id:
        target_sessions = [s for s in sessions if s.session_id == session_id]
        if not target_sessions:
            print(f"Session '{session_id}' not found.")
            return
    else:
        target_sessions = sessions[:limit]

    for session in target_sessions:
        print(f"Session ID : {session.session_id}")
        print(f"Directory  : {session.cwd}")
        if hasattr(session, "tag") and session.tag:
            print(f"Tag        : {session.tag}")
        print("-" * 60)

        messages = get_session_messages(session_id=session.session_id)

        if not messages:
            print("  (no messages)\n")
            continue

        for msg in messages:
            role = getattr(msg, "role", None) or getattr(msg, "type", "unknown")
            content = getattr(msg, "content", None) or getattr(msg, "result", "")

            if isinstance(content, list):
                text_parts = []
                for block in content:
                    if hasattr(block, "text"):
                        text_parts.append(block.text)
                    elif isinstance(block, dict) and block.get("type") == "text":
                        text_parts.append(block.get("text", ""))
                content = " ".join(text_parts)

            if content:
                print(f"  [{role}]: {str(content)[:300]}")

        print()


if __name__ == "__main__":
    import sys

    session_id = sys.argv[1] if len(sys.argv) > 1 else None
    retrieve_chat_history(session_id=session_id)
