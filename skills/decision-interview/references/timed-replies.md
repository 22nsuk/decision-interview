# Timed replies

Read this only when the reply policy is `after <positive duration>` or the user
asked to proceed after a stated wait. Everything in `SKILL.md` still applies.

## Before starting the clock

Show the full question, options, wait and fallback in a replyable channel. Use
a host wait that can receive a reply and wake at the deadline, keeping the turn
active if needed. If the host cannot do both, explain that timed continuation
is unavailable and wait for the reply as under `wait`. A choice UI that returns
only when the user replies cannot time out the interview.

## On wake

Handle any received reply, stop, or policy change first. Act on expiry only
once, after the full interval, while the same question and policy are still
current:

- If the user specified a fallback for this question, apply it within existing
  authority. Reassess the next requested step with that fallback in place,
  including any question that depended on the choice. Identify the delegated
  fallback in the handoff.
- Otherwise, defer the unanswered question. Move to the next independent
  topic, or summarize what is blocked if none remains.

Expiry grants no approval or new authority. Accept a later answer as a revision
and revisit affected decisions.
