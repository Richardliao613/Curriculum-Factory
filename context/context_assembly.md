# Context Assembly

This document defines the canonical Context Package assembly process.

## Assembly Goal

Assemble one complete Context Package before any prompt is built.

The Prompt Builder must consume only the Context Package.

It must never read the repository directly.

## Canonical Assembly Process

### Step 1

Read and validate the Lesson Brief.

Extract:

- Teacher Intent
- Requirements

### Step 2

Run Knowledge Sufficiency.

- if sufficient, continue
- if insufficient, ask the teacher only what is necessary

### Step 3

Finalize Teacher Intent.

Merge any valid clarification answers into the teacher-owned portion of context.

### Step 4

Load Course Context.

Read only the target course files required for the lesson.

### Step 5

Load Lesson Context.

Read only the target lesson files required for the worksheet.

### Step 6

Load Worksheet Framework.

Read the fixed framework rules that determine worksheet structure and output shape.

### Step 7

Load House Style.

Read the teaching behaviour and consistency rules.

### Step 8

Load Generation Policies.

Read the rules that govern how Curriculum Factory should decide and behave.

### Step 9

Load Template Metadata.

Read the fixed output target and template constraints.

### Step 10

Assemble the Context Package.

Use this structure:

Teacher Intent  
+ Requirements  
+ Course Context  
+ Lesson Context  
+ Worksheet Framework  
+ House Style  
+ Generation Policies  
+ Template Metadata  
= Context Package

### Step 11

Pass the Context Package to the Prompt Builder.

The Prompt Builder may render context into a prompt.

It may not fetch extra repository context on its own.

## Completion Rule

Context assembly is complete only when:

- all mandatory context components are present
- priority rules are respected
- least-context filters are respected
- no direct repository reads remain necessary after assembly
