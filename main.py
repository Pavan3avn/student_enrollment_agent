from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain.agents import create_agent
from langgraph.checkpoint.memory import MemorySaver
from langchain_core.messages import HumanMessage

from tools import (
    get_program_info,
    get_deadlines,
    check_application_status,
)
from prompts import SYSTEM_PROMPT

load_dotenv()

DEFAULT_THREAD_ID = "current_student_session"


def build_agent():
    llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)
    tools = [get_program_info, get_deadlines, check_application_status]
    checkpointer = MemorySaver()
    return create_agent(
        model=llm,
        tools=tools,
        system_prompt=SYSTEM_PROMPT,
        checkpointer=checkpointer,
    )


def get_assistant_reply(agent, user_input: str, thread_id: str = DEFAULT_THREAD_ID) -> str:
    config = {"configurable": {"thread_id": thread_id}}
    response = agent.invoke(
        {"messages": [HumanMessage(content=user_input)]},
        config=config,
    )
    messages = response["messages"]
    return next(
        (m.content for m in reversed(messages) if getattr(m, "type", None) == "ai"),
        messages[-1].content,
    )


def main():
    agent = build_agent()
    print("\n===== Student Enrollment Assistant =====\n")
    print("Type 'exit' or 'quit' to end the session.\n")

    while True:
        user_input = input("User: ")

        if user_input.lower() in ["exit", "quit"]:
            print("Goodbye!")
            break

        if not user_input.strip():
            continue

        assistant_reply = get_assistant_reply(agent, user_input)
        print("\nAssistant:", assistant_reply)
        print("\n" + "-" * 60 + "\n")


if __name__ == "__main__":
    main()
