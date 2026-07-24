# JARVIS Copilot - Architecture

## Folder Structure
- src/main.py
- src/jarvis/app.py
- src/jarvis/config.py
- src/jarvis/ui/
- src/jarvis/widgets/
- src/jarvis/core/
- src/jarvis/services/
- src/jarvis/ai/
- src/jarvis/storage/
- src/jarvis/workers/
- src/jarvis/utils/
- src/jarvis/assets/

## Responsibilities
- ui/: UI only
- widgets/: Reusable UI
- core/: State & events
- services/: Business logic
- ai/: Claude integration
- storage/: Settings & cache
- workers/: Background tasks
- utils/: Shared helpers
- assets/: Static resources

## Rules
- Never call AI from widgets.
- Never block the UI thread.
- Never put business logic in MainWindow.

## Data Flow
UI → Service → AI → Renderer → UI

## Events
Prompt Submitted → AI Started → Streaming → Completed → Workspace Updated
