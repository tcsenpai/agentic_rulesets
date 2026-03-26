# Privileged prompts should not be vulnerable to injection attacks

**Key:** `pythonsecurity:S7518`
**Type:** VULNERABILITY
**Severity:** MINOR
**Status:** BETA
**Language:** Python
**Scope:** MAIN
**Repository:** pythonsecurity

**Clean Code Attribute:** COMPLETE (INTENTIONAL)

## Impacts

- **SECURITY**: LOW

## Root Cause

In a Large Language Model conversation, different roles have a clear hierarchy and have distinctly different abilities to influence the
conversation, define its boundaries, and control the actions of other participants.

Nowadays, the trio of `system`, `user`, and `assistant` defining the core roles of many Large Language Model (LLM)
interactions is expanding to include a more diverse set of roles, such as developer, tool, function, and even more nuanced roles in multi-agent
systems.

Injecting unchecked user input in privileged prompts, such as `system`, gives unauthorized third parties the ability to break out of
contexts and constraints that you assume the LLM follows.

### What is the potential impact?

When attackers detect privilege discrepancies while injecting into your LLM application, they then map out their capabilities in terms of actions
and knowledge extraction, and then act accordingly.
  

  The impact is very dependent on the "screenplay" of the intended dialogues between model, user(s), third-parties, tools, which you had in mind while
  designing the application.

Below are some real-world scenarios that illustrate some impacts of an attacker exploiting the vulnerability.

#### Data manipulation

A malicious prompt injection enables data leakages or possibly impacting the LLM discussions of other users.

#### Denial of service and code execution

Malicious prompt injections could allow the attacker to possibly leverage internal tooling such as MCP, to delete sensitive or important data, or
to send tremendous amounts of requests to third-party services, leading to financial losses or getting banned from such services.
  

  This threat is particularly insidious if the attacked organization does not maintain a disaster recovery plan (DRP).

## Resources

## Standards

  - OWASP GenAI - [Top 10 2025 Category LLM01 - Prompt Injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/)

## How To Fix (OpenAI)

In the following piece of code, control over sensitive roles such as `system` and `developer` provides a clear way to exploit
the underlying model, its proprietary knowledge (e.g., RAG), and its capabilities (with MCPs).

The compliant solution revokes any external possibility of controlling sensitive roles by just hardcoding the system and developer messages.

#### Noncompliant code example

```

app = Flask(__name__)
client = OpenAI()

@app.route('/example')
def example()
    payload = request.get_json()
    prompt_text = payload.get('prompt_text')
    system_text = payload.get('sys_text')

    response = client.chat.completions.create(
        model="gpt-3.5-turbo",
        max_tokens=2048,
        messages=[
            {"role": "system", "content": system_text},
            {"role": "user", "content": prompt_text}
        ]
    )

```

## Compliant Solution

```

app = Flask(__name__)
client = OpenAI()

@app.route('/example')
def example()
    payload = request.get_json()
    prompt_text = payload.get('prompt_text')

    response = client.chat.completions.create(
        model="gpt-3.5-turbo",
        max_tokens=2048,
        messages=[
            {"role": "system", "content": "You are 'ExampleBot', a professional AI assistant [...]"},
            {"role": "user", "content": prompt_text}
        ]
    )

```

### How does this work?

#### Explicitly stem the LLM context

While designing an LLM application, and particularly at the stage where you design the system, developer and user prompts that are to be passed to
the model, keep the **principle of least privilege** in mind.

Start by providing any external third-party or user with the least amount of capabilities or information, and only level up their privileges
**intentionally**, e.g. when a situation (like tool calls) requires it.

Another short-term hardening approach is to add AI guardrails to your LLM, such as additional prompts forbidding the model from generating certain
outputs.
  

  While creating these, keep in mind that deny-list-based filtering can be complex to maintain in the long-term **and** can most of the
  time be creatively bypassed.
