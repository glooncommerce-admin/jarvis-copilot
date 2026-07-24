# JARVIS Copilot
# UI Specification (UI_SPEC.md)

Version: 1.0
Status: Approved
Owner: Product

---

# Purpose

This document defines the complete user interface specification for JARVIS Copilot.

It is the single source of truth for all UI implementation.

Every screen, component, interaction, and layout must follow this document.

If there is any conflict between generated code and this specification, this document always takes precedence.

---

# Product Philosophy

JARVIS is NOT a chatbot.

JARVIS is an AI Business Workspace.

The chat is only one interaction mechanism.

Users should feel like they are working inside a professional business operating system rather than talking to an assistant.

The interface should resemble products like:

• Linear
• Notion
• Raycast
• Arc Browser
• Claude Desktop

The experience must feel calm, minimal, premium and highly focused.

---

# Core UX Principles

The interface must be:

• Minimal
• Fast
• Clean
• Professional
• Predictable
• Consistent

Avoid visual noise.

Every pixel should have a purpose.

---

# Layout

JARVIS always runs inside a single application window.

There are no multiple pages.

Everything happens inside one workspace.

The application is divided into five permanent areas.

┌────────────────────────────────────────────────────────────────────┐
│ Header                                                             │
├─────────────┬──────────────────────────────┬────────────────────────┤
│ Sidebar     │ Main Workspace               │ Context Panel          │
│             │                              │                        │
│             │                              │                        │
├─────────────┴──────────────────────────────┴────────────────────────┤
│ Prompt Bar                                                         │
└────────────────────────────────────────────────────────────────────┘

The layout must never change.

Only the content changes.

---

# Header

The header is fixed.

Purpose:

• Current workspace
• AI model
• Processing status
• User profile

The header should never contain navigation.

---

# Sidebar

The sidebar is always visible.

Purpose:

Workspace organization.

It is NOT used for page navigation.

Contains:

• Logo
• Current Workspace
• Conversations
• Recent Projects
• Saved Analyses
• Settings
• User

---

# Main Workspace

The Main Workspace is the heart of JARVIS.

Everything the AI generates appears here.

The workspace should behave like a living document.

Responses are not chat bubbles.

Responses are intelligent blocks.

Examples:

Executive Summary

Sales Dashboard

Forecast

Marketing Analysis

Financial Report

Inventory Analysis

Recommendations

Charts

Tables

Insights

Each response becomes an interactive card.

---

# AI Response System

JARVIS never returns only text when richer UI is possible.

The system automatically chooses the best visualization.

Examples:

Simple Question

↓

Text Card

--------------------------------

Sales Analysis

↓

Dashboard Card

--------------------------------

CSV Analysis

↓

Interactive Table

--------------------------------

Forecast

↓

Chart + KPIs + Summary

--------------------------------

Financial Analysis

↓

Metrics + Recommendations

--------------------------------

Comparison

↓

Side-by-side Comparison Card

---

# Context Panel

The right panel provides context.

It never becomes the primary workspace.

Possible content:

Uploaded files

Active prompts

Suggested actions

Conversation metadata

Quick tools

AI memory

Current task status

---

# Prompt Bar

The prompt bar is permanently visible.

Contains:

Message input

Attach button

Voice button

Send button

The prompt bar never moves.

---

# Empty State

When the application opens:

Display:

Good morning

What would you like to analyze today?

Suggested prompts

Upload button

No conversation history is shown inside the workspace.

---

# Loading State

While the AI is working:

Show progress.

Never freeze the interface.

Possible indicators:

Thinking...

Reading files...

Analyzing...

Generating charts...

Writing recommendations...

The user must always understand what JARVIS is doing.

---

# Results

Results appear progressively.

Do not wait until everything is complete.

Render blocks as soon as they are ready.

Example:

Executive Summary

↓

KPIs

↓

Charts

↓

Recommendations

↓

Action Items

---

# Component Library

The UI is built using reusable components.

Components include:

Sidebar

Header

Workspace

Context Panel

Prompt Bar

AI Response Card

Executive Summary Card

Metric Card

Chart Card

Table Card

Insight Card

Recommendation Card

Action Card

Prompt Suggestion Card

File Card

Status Badge

Notification

Modal

Dialog

Tooltip

Dropdown

Toast

Loading Indicator

Progress Indicator

---

# Visual Style

Dark theme.

Modern.

Minimal.

Premium.

Large spacing.

Rounded corners.

Soft shadows.

No gradients unless necessary.

No decorative elements.

No unnecessary borders.

Every component should feel lightweight.

---

# Typography

Use a modern sans-serif font.

Hierarchy should be clear.

Large titles.

Readable body text.

Consistent spacing.

Never overload the interface.

---

# Animations

Animations should be subtle.

Fast.

Natural.

Purpose-driven.

Examples:

Fade

Slide

Expand

Collapse

Never use animations only for decoration.

---

# Responsive Behavior

The layout must resize smoothly.

Sidebar remains fixed.

Prompt bar remains fixed.

Workspace grows dynamically.

Context panel can collapse on smaller screens.

---

# Accessibility

High contrast.

Keyboard navigation.

Readable typography.

Visible focus states.

Screen reader friendly.

---

# Design Rules

Never create a screen that looks like a traditional chat application.

Never create long walls of text.

Prefer visual components over paragraphs.

Always prioritize business information.

Whitespace is part of the design.

Consistency is more important than creativity.

---

# Future Vision

The workspace should eventually become capable of rendering dynamic business applications generated by the AI.

The AI should decide not only what to answer, but also how to present the answer.

The interface should evolve into an AI Business Operating System rather than a conversational chatbot.

---

End of UI Specification