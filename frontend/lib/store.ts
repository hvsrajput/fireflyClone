"use client";

import { create } from "zustand";

/**
 * Zustand store for player-transcript bidirectional sync.
 *
 * This store is the bridge between the Player and TranscriptPanel components,
 * which are not direct parent/child. It holds:
 * - currentTime: the player's current playback position (seconds)
 * - isPlaying: whether the player is actively playing
 * - activeLineId: the transcript line ID that corresponds to currentTime
 * - playbackRate: current playback speed multiplier
 * - seekTo: a target time that the player should seek to (set by transcript clicks)
 * - seekVersion: incremented each time seekTo changes, so the player can distinguish
 *   between "no new seek" and "seek to the same time again"
 *
 * Flow:
 * 1. Player emits time updates → store.setCurrentTime(t)
 * 2. TranscriptPanel reads currentTime, determines activeLineId, auto-scrolls
 * 3. User clicks a transcript line → store.requestSeek(time) → Player reads seekTo
 */

interface PlayerState {
  currentTime: number;
  isPlaying: boolean;
  activeLineId: number | null;
  playbackRate: number;
  seekTo: number | null;
  seekVersion: number;

  setCurrentTime: (time: number) => void;
  setIsPlaying: (playing: boolean) => void;
  setActiveLineId: (id: number | null) => void;
  setPlaybackRate: (rate: number) => void;
  requestSeek: (time: number) => void;
  clearSeek: () => void;
}

export const usePlayerStore = create<PlayerState>((set) => ({
  currentTime: 0,
  isPlaying: false,
  activeLineId: null,
  playbackRate: 1,
  seekTo: null,
  seekVersion: 0,

  setCurrentTime: (time) => set({ currentTime: time }),
  setIsPlaying: (playing) => set({ isPlaying: playing }),
  setActiveLineId: (id) => set({ activeLineId: id }),
  setPlaybackRate: (rate) => set({ playbackRate: rate }),
  requestSeek: (time) =>
    set((state) => ({
      seekTo: time,
      seekVersion: state.seekVersion + 1,
    })),
  clearSeek: () => set({ seekTo: null }),
}));
