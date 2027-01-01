
# Day 12 - Introduction to n8n

**Date:** 1 January 2027  
**Challenge:** 14 Days of AI Agents  
**Project:** StudyBuddy - AI Study Assistant

## What is n8n?

n8n is a visual workflow automation platform that
connects applications, APIs and AI models using nodes.

It allows us to build automation workflows with
less boilerplate code.

## What I Learned

### 1. Triggers

Triggers start a workflow.

Examples:
- Manual Trigger
- Schedule Trigger
- Webhook
- Chat Trigger

### 2. Nodes

Nodes are individual steps in a workflow.

Examples:
- HTTP Request
- Edit Fields
- IF
- Merge
- Code
- Basic LLM Chain

### 3. JSON Data Flow

Each node receives and passes data as JSON items.

For example, the Wikipedia API returned:
- title
- extract

I used these fields in the next node.

### 4. Expressions

Expressions dynamically access or transform data.

Examples:

`{{ $json.title }}`

`{{ $json.extract.slice(0, 800) }}`

### 5. Credentials

Credentials store API keys and authentication
details securely inside n8n.

I connected my Groq API credential to the
Groq Chat Model node.

## Workflow Built

**Name:** StudyBuddy - Wikipedia AI Summarizer

Workflow:

Manual Trigger
    ↓
HTTP Request
    ↓
Edit Fields
    ↓
Basic LLM Chain
    ↓
Groq Chat Model (connected sub-node)

## Workflow Output

Article title: [Your actual title]

Generated three study bullet points:

1. [Actual output]
2. [Actual output]
3. [Actual output]

## Python vs n8n

In Python, I connect prompts, models and functions
using code.

In n8n, I connect nodes visually and configure
their inputs and outputs.

## Screenshot

`screenshots/day12-workflow.png`

## Files Added

- n8n/day12-intro-workflow.json
- daily/day12.md
- screenshots/day12-workflow.png

## Key Takeaway

I learned how to connect an external API to an LLM
using a visual workflow and transform JSON data
between nodes.

## Next Step

Explore AI Agents, tools, memory and more advanced
automation workflows using n8n.
