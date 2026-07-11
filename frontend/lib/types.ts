/**
 * Shared TypeScript types mirroring the backend Pydantic schemas.
 */

export interface Participant {
  id: number;
  name: string;
  email: string | null;
  avatar_url: string | null;
}

export interface TranscriptLine {
  id: number;
  meeting_id: number;
  speaker: string;
  start_time: number;
  end_time: number;
  text: string;
  order_index: number;
}

export interface Summary {
  id: number;
  meeting_id: number;
  summary_text: string;
  generated_at: string;
}

export interface KeyTopic {
  id: number;
  meeting_id: number;
  title: string;
  timestamp_ref: number | null;
}

export interface ActionItem {
  id: number;
  meeting_id: number;
  text: string;
  assignee: string | null;
  is_complete: boolean;
  created_at: string;
}

export interface MeetingListItem {
  id: number;
  title: string;
  date: string;
  duration_seconds: number;
  audio_url: string | null;
  created_at: string;
  updated_at: string;
  participants: Participant[];
}

export interface MeetingDetail extends MeetingListItem {
  transcript_lines: TranscriptLine[];
  summary: Summary | null;
  key_topics: KeyTopic[];
  action_items: ActionItem[];
}

export interface PaginatedResponse<T> {
  items: T[];
  total: number;
  page: number;
  limit: number;
  total_pages: number;
}

export interface TranscriptSearchResponse {
  lines: TranscriptLine[];
  query: string;
  match_count: number;
  matching_line_ids: number[];
}

export interface MeetingFilters {
  q?: string;
  participant?: string;
  date_from?: string;
  date_to?: string;
  sort?: "recent" | "oldest";
  page?: number;
  limit?: number;
}

export interface GlobalSearchResult {
  meetings: MeetingListItem[];
  transcript_matches: {
    id: number;
    meeting_id: number;
    speaker: string;
    text: string;
    start_time: number;
  }[];
}
