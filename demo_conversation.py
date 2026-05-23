from main import build_agent, get_assistant_reply

DEMO_TURNS = [
    "Hi, what programs do you offer in computer science?",
    "What's the application deadline for that?",
    "I already applied. My ID is APP-1042. What's my status?",
    "Can I get a fee waiver?",
    "What documents do I still need to submit?",
]

LOG_FILE = "demo_conversation_log.txt"


def run_demo(thread_id: str = "demo_session") -> str:
    agent = build_agent()
    lines = [
        "===== Student Enrollment Agent — 5-Turn Demo =====",
        f"Session thread_id: {thread_id}",
        "",
    ]

    for turn_num, user_input in enumerate(DEMO_TURNS, start=1):
        lines.append(f"--- Turn {turn_num} ---")
        lines.append(f"User: {user_input}")
        assistant_reply = get_assistant_reply(agent, user_input, thread_id=thread_id)
        lines.append(f"Assistant: {assistant_reply}")
        lines.append("")

    return "\n".join(lines)


def main():
    log_text = run_demo()
    print(log_text)
    with open(LOG_FILE, "w", encoding="utf-8") as f:
        f.write(log_text)
    print(f"\nLog saved to {LOG_FILE}")


if __name__ == "__main__":
    main()
