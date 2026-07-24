# PRODUCT_SPEC.md

# JARVIS Copilot

## Product Specification

**Current Version:** MVP 0.1

**Document Version:** 1.0

---

# Vision

JARVIS Copilot is an AI-powered desktop application for macOS that enables ecommerce entrepreneurs to understand and manage their business through natural conversations with Claude.

The application is designed around one central idea:

Conversation replaces traditional dashboards.

Instead of navigating reports, filters and spreadsheets, users simply upload their business files and ask questions in natural language.

JARVIS acts as the bridge between the user and Claude.

Claude provides the intelligence.

JARVIS provides the experience.

---

# Product Goal

The purpose of MVP 0.1 is to validate a single hypothesis:

Can an ecommerce entrepreneur replace traditional dashboards by simply talking with Claude?

The MVP is successful if users can upload business files, ask natural questions and receive valuable business insights without needing spreadsheets or manually built dashboards.

---

# Product Principles

The product should always follow these principles.

## Conversation First

Conversation is the primary interface.

Everything else supports the conversation.

---

## AI First

Whenever possible:

Solve problems with Claude before writing additional application logic.

---

## Simplicity First

The simplest solution that satisfies the current MVP is always preferred.

---

## Experience First

User experience always has higher priority than technical elegance.

---

## Desktop Native

The application should feel like a modern macOS desktop application.

Never imitate a web application.

---

## Build Only What Matters

Every feature must contribute directly to improving the conversation between the user and Claude.

If it does not improve the conversation,

it does not belong in the MVP.

---

# Target User

Primary users:

- Ecommerce entrepreneurs
- Shopify store owners
- TikTok Shop sellers
- Amazon sellers
- Small online business owners

Typical user characteristics:

- Works with spreadsheets every day.
- Has limited time.
- Is not a data analyst.
- Wants answers instead of reports.
- Uses AI regularly.

---

# User Problems

Current workflow:

Export reports.

Open Excel.

Open Shopify.

Open TikTok Shop.

Compare numbers manually.

Look for trends.

Spend time understanding what happened.

Desired workflow:

Open JARVIS.

Upload files.

Ask questions.

Receive answers.

Make decisions.

---

# Assumptions

This specification assumes:

- Desktop-only application.
- macOS is the first supported platform.
- Claude is the primary intelligence layer.
- Users manually upload business files.
- Business reasoning belongs to Claude.
- Python manages the user experience.
- Internet connection is available.

If any assumption changes,

this specification must be reviewed.

---

# User Journey

The desired experience is:

1. User opens JARVIS.

2. JARVIS loads.

3. Optional startup sound plays.

4. User sees a clean conversation interface.

5. User drags one or more business files into the application.

6. Files are uploaded to Claude.

7. Claude analyzes the data.

8. JARVIS presents the analysis.

9. User asks follow-up questions.

10. Conversation continues naturally.

The user should never feel they are operating analytics software.

They should feel they are talking to an intelligent business advisor.

---

# MVP Scope

MVP 0.1 includes only the minimum functionality required to validate the product.

Included:

- Desktop application
- Chat interface
- Drag & Drop file upload
- Claude integration
- Conversation history (current session)
- Quick prompts
- Settings screen
- Optional voice output
- Optional startup sound

Everything else belongs to future versions.

---

# Application Structure

The MVP contains only three screens.

## Home

Contains:

- Conversation
- Drag & Drop area
- Quick prompts
- Uploaded files
- Message input

---

## History

Displays previous conversations.

No advanced filtering is required for MVP 0.1.

---

## Settings

Contains:

- Claude API Key
- Voice settings
- Startup sound
- Theme preferences

---

# Core Features

## Chat

Natural conversation with Claude.

---

## File Upload

Support Drag & Drop.

Support multiple files.

---

## Supported File Types

- Excel (.xlsx)
- CSV
- PDF

Future formats require approval.

---

## Claude Integration

Claude performs:

- Analysis
- Summaries
- Recommendations
- Comparisons
- Insights

Python never duplicates this reasoning.

---

## Quick Prompts

Examples:

- Daily Highlights
- Executive Dashboard
- Financial Summary
- Weekly Comparison
- Top Products
- Opportunities
- Risks
- Marketing Review

Quick prompts simply send predefined prompts to Claude.

---

## Voice

Optional.

Claude responses may be spoken.

---

# Non Goals

The following are explicitly excluded from MVP 0.1.

- Dashboards built in Python
- KPI calculation engine
- Local database
- Cloud synchronization
- Team collaboration
- Notifications
- Background jobs
- Scheduled reports
- APIs
- Plugin system
- Authentication
- User accounts
- Mobile application
- Web application

---

# Technical Constraints

Platform:

macOS

Language:

Python 3.12+

Framework:

PySide6

AI Provider:

Anthropic Claude API

Version Control:

Git

IDE:

Visual Studio Code

Architecture should remain as small as possible.

---

# Success Criteria

The MVP is complete when a user can:

- Launch the application.
- Upload one or more ecommerce files.
- Ask questions naturally.
- Receive accurate responses from Claude.
- Continue a conversation about the uploaded data.
- Complete an analysis without opening Excel again.

---

# Future Roadmap

## MVP 0.2

- Better conversation history
- Improved file management
- Better prompt library
- Multiple conversation sessions

---

## MVP 0.3

- Multi-file contextual analysis
- Better voice interaction
- Custom prompt templates

---

## Version 1.0

- Complete desktop AI copilot experience
- Refined UI
- Advanced conversation management
- Production-ready application

---

# Open Questions

These items remain intentionally undecided.

- Local conversation persistence.
- Exporting conversations.
- Multi-provider AI support.
- Additional file formats.
- Cross-platform support.
- Local AI models.

These questions should only be addressed when they become necessary.

---

# Definition of MVP Success

If an ecommerce entrepreneur can start the application in the morning, upload their Shopify and TikTok Shop reports, ask:

"What happened yesterday?"

receive a useful answer from Claude,

continue asking follow-up questions,

and make business decisions without opening Excel,

then MVP 0.1 has successfully achieved its goal.