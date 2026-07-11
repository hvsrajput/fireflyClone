# Fireflies.ai Clone

A full-stack meeting transcription and notes platform clone, built as an SDE Fullstack assignment. Features include a meetings library, interactive transcript playback with waveform visualization, AI-generated summaries, action items management, and full CRUD operations.

## Tech Stack

### Frontend
| Technology | Purpose |
|---|---|
| **Next.js 16** (App Router) | React framework with server components, file-based routing |
| **TypeScript** (strict) | Type-safe development |
| **Tailwind CSS v4** | CSS-first design tokens via `@theme`, utility-first styling |
| **shadcn/ui** (Radix) | Accessible, composable base components (Button, Dialog, Tabs, etc.) |
| **Motion** (`motion/react`) | Subtle page transitions, list stagger, modal enter/exit animations |
| **Zustand** | Lightweight store for player-transcript bidirectional sync — chosen over Context because the Player and TranscriptPanel are not parent/child and need shared mutable state with minimal re-renders |
| **TanStack Query** | Server state management with caching, cache invalidation on mutations, and optimistic updates for action item toggles |
| **React Hook Form + Zod** | Performant form handling with schema validation |
| **wavesurfer.js** | Authentic waveform audio player matching Fireflies's UI pattern |
| **next-themes** | Dark/light mode toggle |
| **date-fns** | Date formatting and relative time |
| **react-dropzone** | Drag-and-drop transcript file upload |
| **lucide-react** | Icon set (functional icons only, per design direction) |

### Backend
| Technology | Purpose |
|---|---|
| **FastAPI** | High-performance Python API framework |
| **SQLAlchemy 2.0** | ORM with `Mapped`/`mapped_column` type-safe syntax |
| **SQLite** | Simple file-based database, zero-config |
| **Pydantic v2** | Request/response validation |
| **Alembic** | Migration framework (scaffolded, baseline migration pending) |

## Setup Instructions

### Prerequisites
- Node.js 18+
- Python 3.11+

### Backend
```bash
cd backend
python3 -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt

# Start the server (auto-seeds database on first run)
uvicorn app.main:app --reload --port 8000
```

The database is automatically created and seeded with 8 sample meetings on first startup.

### Frontend
```bash
cd frontend
npm install
npm run dev
```

Open [http://localhost:3000](http://localhost:3000) in your browser.

### Environment Variables

**Frontend** (`frontend/.env.local`):
```
NEXT_PUBLIC_API_URL=http://localhost:8000/api
```

**Backend** (`backend/.env`):
```
DATABASE_URL=sqlite:///./fireflies.db
# Optional: OPENAI_API_KEY=sk-... (for AI summary regeneration)
```

## Architecture Overview

```
Frontend (Next.js :3000)  ──HTTP──>  Backend (FastAPI :8000)
     │                                      │
     ├── app/(pages)/          ┌────────────┤
     │   ├── page.tsx          │  Routers   │
     │   ├── meetings/[id]/    │  Services  │
     │   ├── integrations/     │  Models    │
     │   ├── settings/         │  Schemas   │
     │   └── team/             └────────────┤
     ├── app/components/                    │
     │   ├── ui/ (shadcn)                   │
     │   ├── Player.tsx          SQLite DB  │
     │   ├── TranscriptPanel.tsx  (seeded)  │
     │   └── SummaryPanel.tsx               │
     └── lib/                               │
         ├── queries.ts (TanStack Query)    │
         ├── store.ts (Zustand)             │
         └── api-client.ts                  │
```

### Key Patterns

- **`(pages)`** is a Next.js route group — provides organizational structure without affecting URL paths
- **`app/components/ui/`** holds shadcn/ui primitives; composed components live in `app/components/`
- **Zustand store** bridges the Player and TranscriptPanel: Player writes `currentTime` on playback; TranscriptPanel reads it to highlight the active line and auto-scroll. Clicking a transcript line writes `seekTo`, which the Player reads and seeks to.
- **TanStack Query** handles all data fetching with cache invalidation on CRUD mutations and optimistic updates for action item checkbox toggles
- **Backend services layer** separates business logic from thin FastAPI routers

## Database Schema

```mermaid
erDiagram
    meetings ||--o{ meeting_participants : has
    meetings ||--o{ transcript_lines : contains
    meetings ||--o| summaries : has
    meetings ||--o{ key_topics : has
    meetings ||--o{ action_items : has
    participants ||--o{ meeting_participants : joins

    meetings {
        int id PK
        string title
        datetime date
        int duration_seconds
        string audio_url
        datetime created_at
        datetime updated_at
    }
    participants {
        int id PK
        string name
        string email
    }
    meeting_participants {
        int meeting_id FK
        int participant_id FK
    }
    transcript_lines {
        int id PK
        int meeting_id FK
        string speaker
        float start_time
        float end_time
        text text
        int order_index
    }
    summaries {
        int id PK
        int meeting_id FK
        text summary_text
        datetime generated_at
    }
    key_topics {
        int id PK
        int meeting_id FK
        string title
        float timestamp_ref
    }
    action_items {
        int id PK
        int meeting_id FK
        string text
        string assignee
        bool is_complete
        datetime created_at
    }
```

## API Overview

| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/api/meetings` | List meetings (search, filter, sort, paginate) |
| `POST` | `/api/meetings` | Create a new meeting |
| `GET` | `/api/meetings/participants` | List all participants (for filter dropdown) |
| `GET` | `/api/meetings/search?q=` | Global search across meetings and transcripts |
| `GET` | `/api/meetings/{id}` | Get meeting detail (transcript, summary, topics, action items) |
| `PATCH` | `/api/meetings/{id}` | Update meeting metadata |
| `DELETE` | `/api/meetings/{id}` | Delete meeting (cascades to all related data) |
| `GET` | `/api/meetings/{id}/transcript?q=` | Get transcript with optional in-transcript search |
| `POST` | `/api/meetings/{id}/action-items` | Create action item |
| `PATCH` | `/api/action-items/{id}` | Update action item (text, completion, assignee) |
| `DELETE` | `/api/action-items/{id}` | Delete action item |

## Assumptions & Trade-offs

- **Backend Hosting / Persistence**: The demo is hosted on Vercel's serverless Python runtime. Because Vercel has an ephemeral, read-only filesystem, the backend bundles a pre-seeded SQLite database (`fireflies.seed.db`) that is copied to the `/tmp` directory on every cold start. This means the app will always load with 8 fully populated meetings, and you can create/edit/delete meetings normally during a session. However, any changes you make will be reset when the serverless function spins down (after a few minutes of inactivity). To experience true persistence, run the app locally following the Setup guide.
- **Mock Audio**: Since real meeting audio recordings aren't available, the player uses a set of 3 silent placeholder `.mp3` files mapped to meeting duration. The waveform is rendered dynamically via `wavesurfer.js` using mock peaks.
- **Authentication**: Authentication is out of scope. The app assumes a single default logged-in user.
- **LLM / Transcription**: Real-time transcription and LLM-generated summaries are out of scope. Summaries and transcripts are pre-seeded or generated from a generic template in the mock layer.

### Conscious Scope Cuts (Prioritized Out)
The following bonus features from the prompt were intentionally deprioritized for time:

1. **Tags/topics filtering** — the key topics feature exists but without a cross-meeting tag system
2. **Comments/highlights on transcript segments** — would require additional models and UI; deferred
3. **"Ask a question about this meeting" LLM chat** — requires LLM integration which is stubbed; deferred
4. **Per-user dark mode persistence** — dark mode works via next-themes but isn't persisted per-user (no auth system)

### Implemented Bonus Features
1. ✅ **Global search** (Cmd+K command palette) across meetings and transcripts
2. ✅ **Export** meeting as Markdown or TXT
3. ✅ **Dark mode** toggle via next-themes

## Running Tests

### Backend
```bash
cd backend
source venv/bin/activate
python -m pytest tests/ -v
```

16 tests covering all API endpoints, search, pagination, CRUD, and error handling.
