"use client";

/**
 * TanStack Query hooks for all backend API calls.
 * Centralizes data fetching, caching, and mutation logic.
 */

import { useQuery, useMutation, useQueryClient } from "@tanstack/react-query";
import { toast } from "sonner";
import api from "./api-client";
import type {
  MeetingListItem,
  MeetingDetail,
  PaginatedResponse,
  TranscriptSearchResponse,
  MeetingFilters,
  Participant,
  ActionItem,
  GlobalSearchResult,
} from "./types";

// ─── Query Keys ───

export const queryKeys = {
  meetings: (filters?: MeetingFilters) => ["meetings", filters] as const,
  meeting: (id: number) => ["meeting", id] as const,
  transcript: (id: number, q?: string) => ["transcript", id, q] as const,
  participants: () => ["participants"] as const,
  globalSearch: (q: string) => ["globalSearch", q] as const,
};

// ─── Queries ───

export function useMeetings(filters: MeetingFilters = {}) {
  return useQuery({
    queryKey: queryKeys.meetings(filters),
    queryFn: () =>
      api.get<PaginatedResponse<MeetingListItem>>("/meetings", {
        q: filters.q,
        participant: filters.participant,
        date_from: filters.date_from,
        date_to: filters.date_to,
        sort: filters.sort || "recent",
        page: filters.page || 1,
        limit: filters.limit || 12,
      }),
  });
}

export function useMeeting(id: number) {
  return useQuery({
    queryKey: queryKeys.meeting(id),
    queryFn: () => api.get<MeetingDetail>(`/meetings/${id}`),
    enabled: id > 0,
  });
}

export function useTranscript(meetingId: number, searchQuery?: string) {
  return useQuery({
    queryKey: queryKeys.transcript(meetingId, searchQuery),
    queryFn: () =>
      api.get<TranscriptSearchResponse>(`/meetings/${meetingId}/transcript`, {
        q: searchQuery,
      }),
    enabled: meetingId > 0,
  });
}

export function useParticipants() {
  return useQuery({
    queryKey: queryKeys.participants(),
    queryFn: () => api.get<Participant[]>("/meetings/participants"),
  });
}

export function useGlobalSearch(q: string) {
  return useQuery({
    queryKey: queryKeys.globalSearch(q),
    queryFn: () => api.get<GlobalSearchResult>("/meetings/search", { q }),
    enabled: q.length > 0,
  });
}

// ─── Mutations ───

export function useCreateMeeting() {
  const queryClient = useQueryClient();
  return useMutation({
    mutationFn: (data: {
      title: string;
      date: string;
      duration_seconds: number;
      participants: { name: string; email?: string }[];
      transcript_text?: string;
    }) => api.post<MeetingDetail>("/meetings", data),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ["meetings"] });
      queryClient.invalidateQueries({ queryKey: ["participants"] });
      toast.success("Meeting created successfully");
    },
    onError: () => {
      toast.error("Failed to create meeting");
    },
  });
}

export function useUpdateMeeting() {
  const queryClient = useQueryClient();
  return useMutation({
    mutationFn: ({ id, ...data }: { id: number; title?: string; date?: string; duration_seconds?: number }) =>
      api.patch<MeetingDetail>(`/meetings/${id}`, data),
    onSuccess: (data) => {
      queryClient.invalidateQueries({ queryKey: ["meetings"] });
      queryClient.invalidateQueries({ queryKey: queryKeys.meeting(data.id) });
      toast.success("Meeting updated");
    },
    onError: () => {
      toast.error("Failed to update meeting");
    },
  });
}

export function useDeleteMeeting() {
  const queryClient = useQueryClient();
  return useMutation({
    mutationFn: (id: number) => api.delete(`/meetings/${id}`),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ["meetings"] });
      toast.success("Meeting deleted");
    },
    onError: () => {
      toast.error("Failed to delete meeting");
    },
  });
}

export function useCreateActionItem(meetingId: number) {
  const queryClient = useQueryClient();
  return useMutation({
    mutationFn: (data: { text: string; assignee?: string }) =>
      api.post<ActionItem>(`/meetings/${meetingId}/action-items`, data),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: queryKeys.meeting(meetingId) });
      toast.success("Action item added");
    },
    onError: () => {
      toast.error("Failed to add action item");
    },
  });
}

export function useUpdateActionItem(meetingId: number) {
  const queryClient = useQueryClient();
  return useMutation({
    mutationFn: ({ id, ...data }: { id: number; text?: string; is_complete?: boolean }) =>
      api.patch<ActionItem>(`/action-items/${id}`, data),
    // Optimistic update for toggle completion
    onMutate: async (variables) => {
      await queryClient.cancelQueries({ queryKey: queryKeys.meeting(meetingId) });
      const previous = queryClient.getQueryData<MeetingDetail>(queryKeys.meeting(meetingId));

      if (previous && variables.is_complete !== undefined) {
        queryClient.setQueryData<MeetingDetail>(queryKeys.meeting(meetingId), {
          ...previous,
          action_items: previous.action_items.map((item) =>
            item.id === variables.id ? { ...item, is_complete: variables.is_complete! } : item
          ),
        });
      }

      return { previous };
    },
    onError: (_err, _variables, context) => {
      if (context?.previous) {
        queryClient.setQueryData(queryKeys.meeting(meetingId), context.previous);
      }
      toast.error("Failed to update action item");
    },
    onSettled: () => {
      queryClient.invalidateQueries({ queryKey: queryKeys.meeting(meetingId) });
    },
  });
}

export function useDeleteActionItem(meetingId: number) {
  const queryClient = useQueryClient();
  return useMutation({
    mutationFn: (id: number) => api.delete(`/action-items/${id}`),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: queryKeys.meeting(meetingId) });
      toast.success("Action item deleted");
    },
    onError: () => {
      toast.error("Failed to delete action item");
    },
  });
}
