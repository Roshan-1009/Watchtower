# Watchtower | Semester project handoff

## Goal

Build a defensive security monitoring project over one semester. Each milestone should deliver a useful standalone tool. The final demonstration should follow a synthetic event from a file through analysis to a dashboard and an explainable alert.

## Learning preferences

The student has worked through TryHackMe and Hack The Box labs and is learning to develop software independently. Teach one concept at a time. Trace concrete input through the code and explain unfamiliar Python syntax. Let the student attempt core features. Give hints first and explain when to use Codex for review, tests or debugging. Include a short viva question at each checkpoint.

## Proposed progression

1. Command-line log analyzer in Python.
2. Searchable log storage and web dashboard using MySQL, FastAPI and React.
3. Configurable event monitoring and correlation.
4. Live event processing and incident timelines.
5. Optional anomaly detection experiment if time and evaluation data permit.

Semester dates, assessment requirements and team size remain open. Preserve time for testing, documentation and a final demo.

## Current checkpoint

- MVP 1, v0.1 starter. The assistant supplied the file reader, a synthetic sample and three reader tests. The student's first implementation is pending.
- Run `python watchtower.py` and `python -m unittest -v` inside the project folder.
- Next task for v0.2 is to count failed login events. The sample has eight nonblank records and three failed logins. The last event is a report view. It mentions a failure in its topic.
- Ask the student to explain the position of each counter and why the report view should be excluded. Review their code before moving on to reusable parsing.

## Keeping the project portable

After each milestone, record the version, work completed, decisions, test results and next exercise here. Keep a copy with the code outside the chat. To resume in another account, provide this document and the latest source files. Ask the mentor to continue from the current checkpoint.
