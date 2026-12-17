# Week 2 - Day 1: Prompt Engineering

This example uses Groq and a structured prompt to classify a customer complaint.

## Prompt Structure

The prompt defines a role, task, constraints, output format, examples, and fallback behavior.

```text
ROLE: Support assistant for a mobile/laptop company
TASK: Classify the complaint
CONSTRAINTS: billing, technical, return, or OTHER
OUTPUT FORMAT: One word only
FALLBACK: OTHER for unrelated complaints
```

## Example

Input:

```text
My laptop is not working.
```

Prompt result:

```text
technical
```

## Run

```powershell
.\.venv\Scripts\python.exe .\prompt_engineering.py
```

Create a local `.env` file containing:

```text
GROQ_API_KEY=your_api_key_here
```

Do not commit `.env` or API keys.
