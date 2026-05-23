# Procedure Followed — Student Enrollment Agent

This document describes how I approached and completed the assignment: what I built, the decisions I made along the way, and how I verified that the agent behaves as required.

---

## What I set out to build

The goal was a chat assistant that acts like a university enrollment helper. A student should be able to ask about programs, deadlines, and their application status in normal language — including follow-up questions like “what about the deadline for that?” — and get accurate answers grounded in real data, not guesses from the model.

The agent also needed to remember earlier parts of the conversation (for example, an applicant ID mentioned once should not be asked for again), and to handle questions it cannot answer by pointing the student to a human counselor rather than making something up.

---

## My overall approach

I broke the work into four parts:

1. **Data** — Store programs, deadlines, and applications in a simple Python file (`data.py`) so all answers come from one trusted source.

2. **Tools** — Expose that data through three functions the agent can call: program lookup, deadline lookup, and application status. The model should use these whenever a question is factual.

3. **Agent behavior** — Use LangChain’s agent setup with a clear system prompt that tells the model when to use tools, how to use conversation context, and when to escalate.

4. **Conversation memory** — Keep each chat session continuous so pronouns like “that” and earlier details (like `APP-1042`) still make sense on later turns.

I used Python with OpenAI’s `gpt-4o-mini` model, LangChain for the agent and tools, and LangGraph’s in-memory checkpointer to hold session history.

---

## How the agent works (in practice)

When a student sends a message, the agent reads it together with prior messages in the same session. It then decides whether it needs to call a tool.

- If the question is about programs or deadlines, it calls the matching tool with something like `"computer science"` or a specific program name.
- If the question is about application status, it calls the status tool with the applicant ID.
- After the tool returns data, the model turns that into a clear, friendly reply.

If no tool can help (for example, a fee waiver question), the agent does not invent policy. It explains that an enrollment counselor would be the right person to ask and offers to connect the student.

This loop — understand the message, call tools if needed, then respond — is what satisfies the assignment’s requirement for an agent that reasons, executes tools, and answers in natural language.

---

## Tools and data design

All factual content lives in `data.py`. The three tools in `tools.py` only read from that file.

**Program information** — Students can ask by broad area (e.g. “computer science”) and get a list of programs, or ask about one program by name and get duration, tuition, and prerequisites.

**Deadlines** — Same idea: search by category or by a single program. The tool returns application, document, and decision dates.

**Application status** — Given an ID such as `APP-1042`, the tool returns the student’s name, program, status, what to do next, and any missing documents.

I wrote the tool descriptions so the model knows when to use each one and what to pass as input (especially using `"computer science"` for category-style questions).

---

## Handling multi-turn conversation

Students rarely ask everything in one message. They might ask about CS programs first, then say “what’s the deadline for that?” without repeating “computer science.”

To support that, each chat session uses a fixed `thread_id`. Every new message is added to the same thread, so the model still sees what was discussed before. The system prompt also tells it to reuse an applicant ID once the student has shared it, and not to ask again on later turns.

This is how turn 5 (“what documents do I still need?”) can work without the student repeating `APP-1042` — the agent already knows it from turn 3.

---

## Prompting and escalation

The system prompt in `prompts.py` is the main guide for behavior. It stresses:

- Use tools for facts; do not guess.
- Use earlier messages to interpret vague references.
- For topics outside the tools (fee waivers, financial aid, etc.), use the counselor escalation line from the assignment.

That keeps responses consistent with the brief and avoids the agent acting like it has policies it does not actually have in the data.

---

## How I tested the assignment conversation

The brief asks for a specific five-turn dialogue. I automated that in `demo_conversation.py` so the same script can be run anytime and the full transcript saved to `demo_conversation_log.txt`.

The conversation covered:

1. **Programs in computer science** — The agent listed Artificial Intelligence and Machine Learning, Cybersecurity, and Software Engineering.
2. **Deadlines for “that”** — Without restating the category, it returned deadlines for those CS programs.
3. **Status for APP-1042** — It reported Documents Pending and the next steps.
4. **Fee waiver** — No tool applies; it escalated to an enrollment counselor.
5. **Missing documents** — Using context from earlier turns, it listed transcripts and a recommendation letter still needed.

The complete input/output log is in `demo_conversation_log.txt` in the project folder.

---

## Project layout (brief)

- `main.py` — Builds the agent and runs the interactive chat.
- `tools.py` — The three tools backed by `data.py`.
- `data.py` — Mock university data.
- `prompts.py` — System instructions for the agent.
- `demo_conversation.py` — Runs the five-turn test.
- `README.md` — How to run locally or with Docker.
- `Dockerfile` — Container setup for submission.

---

## Running the project

Setup requires an OpenAI API key in a `.env` file (see `.env.example`).

**Locally:** install dependencies from `requirements.txt`, then run `python main.py` for interactive chat or `python demo_conversation.py` for the test log.

**With Docker:** build the image, pass the `.env` file, and run the container as described in `README.md`.

---
