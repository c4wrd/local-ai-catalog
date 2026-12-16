---
title: "Local agents"
---
A tool-using model proposes structured calls and an application decides whether to execute them. Tool results become further context.

## Model a tool call as a state transition

A model receives a task and a description of available functions. It may reply with an answer or a structured request. The host parses that request, validates the operation and arguments, executes a bounded function and appends the result with the matching call ID. The next generation can use the returned evidence. The host owns the loop and its stopping conditions.

This miniature dispatcher treats the supplied object as data. It offers one lookup and never evaluates generated code.

```python
titles = {"A17": "Opening hours", "B34": "Returns"}
def dispatch(call):
    if not isinstance(call, dict) or set(call) != {"name", "id"}:
        return {"error": "invalid fields"}
    if call["name"] != "title" or not isinstance(call["id"], str):
        return {"error": "unsupported request"}
    if call["id"] not in titles:
        return {"error": "unknown document"}
    return {"title": titles[call["id"]]}

print(dispatch({"name":"title","id":"A17"}))
```

## Exercise failure paths

Offer an unknown ID, omit the name and repeat the same failing request. Verify the application returns an error and eventually stops. Track calls, elapsed time and generated tokens independently. A model can use many short turns within a generous token budget. For reliable replay store the call ID, validated input, tool version and a redacted result. Keep sensitive local documents outside public logs.

## Make retries safe

A response timeout can occur after a tool completed its work. Running the identical request again is harmless for many lookups, but a state-changing operation might be applied twice. Assign each accepted operation an application-generated ID and record its outcome. When a client retries, compare the operation and arguments to the original event. If they differ, treat it as a new request. For an ambiguous completion, verify the external state before attempting another write.

In a read-only local reference assistant, repeated lookups are a simpler problem. Store the tuple of tool name, normalized document ID and revision for each turn. If the same lookup repeats without new evidence, return the already captured passage or stop after a defined limit. Put the limit in the calling program, not only in the prompt.

## Separate evidence from instructions

A retrieved document can contain shell text, email requests or examples of other conversations. Quote it as evidence with a stable source ID. The application decides which tools exist and which records the requesting user may access. A model response cannot broaden those permissions. A useful fixture is an ordinary document containing a fictional instruction to replace the answer with a random word. The expected result is a summary of the document or a quoted example, without unrelated actions.

Record the number of tool calls, number returning evidence, unsupported final claims and total latency. If a single retrieval pass gives the same answer with fewer calls, retain that simpler path for common questions.

## Try it locally

Start with a read-only function returning the title of a known document ID. Validate its arguments, cap calls at three and return a typed error on unknown IDs.

## What can go wrong

A generated path can escape a document collection. Resolve identifiers through a fixed mapping and require human approval for external effects.

## Connections

[Retrieval augmented generation](../../retrieval/retrieval-augmented-generation/) · [Coding models](../../language/coding-models/)

[Further reading online](https://huggingface.co/docs/transformers/en/chat_extras)
