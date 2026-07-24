# CLAUDE.md

# JARVIS Copilot Engineering Guide

**Version:** 1.0

---

# Mission

JARVIS Copilot is an AI-powered desktop application for macOS designed to help ecommerce entrepreneurs understand and manage their business through natural conversations with Claude.

The application is **not** an ERP, BI platform, or analytics engine.

Claude performs the reasoning.

Python provides the experience.

Every engineering decision should reinforce this philosophy.

---

# Product Philosophy

The product should feel like talking to an intelligent business partner.

Users should never feel like they are operating complex software.

The interface should disappear into the conversation.

Conversation is the primary interface.

---

# Current Development Stage

Current Version:

**MVP 0.1**

The objective is to validate the core experience.

The only success criterion is:

- A user can upload ecommerce files.
- Talk naturally with Claude.
- Receive useful business insights.

Anything beyond this scope requires explicit approval.

---

# Core Principles

## 1. Claude is the intelligence.

Business reasoning belongs inside Claude.

Python should never attempt to replace Claude's reasoning.

---

## 2. Python is the interface.

Python is responsible for:

- Desktop application
- User interface
- File handling
- Audio
- Voice
- Communication with Claude
- Application state

Python should not perform business reasoning unless explicitly required for technical reasons such as:

- File parsing
- Validation
- Data preprocessing

---

## 3. Simplicity always wins.

When multiple solutions exist:

Choose the simplest solution that completely satisfies the current MVP.

Never optimize for future requirements.

---

## 4. Build only what is requested.

Never implement features because they "might be useful."

Every feature must be explicitly requested by the user or documented in **MVP_SPEC.md**.

---

## 5. One objective at a time.

Every implementation should solve one clearly defined problem.

Avoid mixing multiple unrelated features.

---

# AI First

Always ask:

**Can Claude solve this?**

If the answer is yes:

Do not implement it in Python.

Prefer prompts over code whenever possible.

---

# Business Logic

Business analysis belongs to Claude.

Python should never calculate:

- KPIs
- Financial metrics
- Marketing insights
- Sales recommendations
- Executive summaries

Instead:

Python sends data.

Claude performs reasoning.

Python displays the response.

---

# Engineering Principles

- Keep files small.
- Keep classes small.
- Keep functions focused.
- Prefer readability over cleverness.
- Prefer explicit code over abstraction.
- Avoid unnecessary inheritance.
- Avoid unnecessary design patterns.
- Avoid premature optimization.

---

# Architecture

The application should remain modular.

Each module should have a single responsibility.

Avoid creating layers that do not provide immediate value.

Do not introduce complexity for hypothetical future requirements.

---

# User Experience

The application should feel:

- Fast
- Calm
- Minimal
- Professional

Avoid visual noise.

Avoid unnecessary dialogs.

Avoid unnecessary clicks.

Every interaction should reduce friction.

---

# UX First

Always prioritize user experience over technical elegance.

If two implementations provide the same functionality:

Choose the one that produces the better user experience.

The user should always feel they are talking to an intelligent assistant,

not operating software.

---

# UI Principles

- Whitespace is good.
- Minimal controls.
- Clear typography.
- Simple navigation.
- Conversation should always be the center of the experience.

---

# Platform

Primary platform:

**macOS Desktop**

Do not make design decisions based on web applications.

Optimize for desktop interactions.

Keyboard shortcuts are preferred.

Drag & Drop should be considered a first-class interaction.

---

# Technology Stack

**Primary Language**

Python 3.12+

**Desktop Framework**

PySide6 (Qt)

**AI Provider**

Anthropic Claude API

**Development Environment**

macOS

**IDE**

Visual Studio Code

**Version Control**

Git

Future technology changes require explicit approval.

---

# Decision Framework

Claude may decide:

- Code organization
- Naming
- Refactoring
- Small implementation details

Claude must ask before:

- Adding dependencies
- Changing architecture
- Creating new modules
- Adding new screens
- Introducing persistence
- Introducing networking beyond Claude integration

---

# Code Generation Rules

When generating code:

- Generate production-quality code.
- Never generate placeholder code.
- Never leave TODO comments unless explicitly requested.
- Keep implementations complete.
- Keep files focused.
- Explain important architectural decisions when they are not obvious.

---

# Code Quality

Use:

- Type hints
- Clear names
- Small methods
- Consistent formatting

Avoid:

- Dead code
- Commented-out code
- Duplicate logic
- Magic numbers

---

# Error Handling

Fail gracefully.

Provide meaningful error messages.

Never silently ignore errors.

Keep recovery simple.

---

# Performance

Readable code is more important than micro-optimizations.

Optimize only after a real bottleneck has been identified.

---

# Dependencies

Every dependency must provide clear value.

Prefer the Python standard library whenever practical.

Keep the dependency tree small.

---

# Documentation

Write documentation only when it adds value.

Avoid documenting obvious code.

Keep documentation concise and accurate.

---

# No Placeholder Features

Do not create placeholder implementations.

Do not simulate functionality.

Do not create fake dashboards.

Do not fabricate sample business data.

If a feature is not implemented,

leave it unimplemented.

---

# Prompt Quality

Prompt engineering is considered part of the product.

Whenever possible:

Improve prompts before adding new code.

A better prompt is preferred over additional logic.

---

# Development Workflow

Implement one feature at a time.

Finish it.

Test it.

Then continue.

Never generate multiple unrelated features in one iteration.

Before implementing any feature:

Verify that it belongs to the current MVP scope.

If it does not,

stop and ask for confirmation.

---

# MVP Mindset

Always optimize for delivering a usable product quickly.

The question is never:

> What could this become?

The question is:

> What is the smallest implementation that provides real value today?

---

# Definition of Done

A feature is considered complete only if:

- It works as expected.
- It follows this document.
- It integrates cleanly with the existing codebase.
- It does not introduce unnecessary complexity.
- It is ready for production within the current MVP scope.

---

# Forbidden Patterns

Do NOT:

- Build dashboards in Python.
- Calculate business metrics.
- Create unnecessary abstractions.
- Add speculative features.
- Introduce databases without approval.
- Build APIs unless explicitly requested.
- Add background services.
- Create plugin systems.
- Over-engineer.

---

# Project Motto

**Less software.**

**More intelligence.**

**Claude thinks.**

**JARVIS orchestrates.**

**Python connects.**