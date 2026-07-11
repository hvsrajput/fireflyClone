"use client";

/**
 * Interactive transcript panel with bidirectional player sync.
 *
 * - Reads currentTime from Zustand store to determine active line
 * - Auto-scrolls to active line with smooth scrolling
 * - Clicking a line calls requestSeek() which the Player reads
 * - Supports in-transcript search with match highlighting and prev/next navigation
 */

import { useRef, useEffect, useState, useCallback, useMemo } from "react";
import { Search, ChevronUp, ChevronDown, X } from "lucide-react";
import { motion, AnimatePresence } from "motion/react";
import { Input } from "@/app/components/ui/input";
import { Button } from "@/app/components/ui/button";
import { ScrollArea } from "@/app/components/ui/scroll-area";
import { usePlayerStore } from "@/lib/store";
import { useDebounce } from "@/lib/hooks/use-debounce";
import type { TranscriptLine } from "@/lib/types";

function formatTimestamp(seconds: number): string {
  const m = Math.floor(seconds / 60);
  const s = Math.floor(seconds % 60);
  return `${m}:${s.toString().padStart(2, "0")}`;
}

interface TranscriptPanelProps {
  lines: TranscriptLine[];
}

export function TranscriptPanel({ lines }: TranscriptPanelProps) {
  const scrollRef = useRef<HTMLDivElement>(null);
  const lineRefs = useRef<Map<number, HTMLDivElement>>(new Map());
  const [searchQuery, setSearchQuery] = useState("");
  const [searchOpen, setSearchOpen] = useState(false);
  const [currentMatchIndex, setCurrentMatchIndex] = useState(0);
  const debouncedSearch = useDebounce(searchQuery, 200);

  const { currentTime, activeLineId, setActiveLineId, requestSeek } = usePlayerStore();

  // Determine active line based on currentTime
  useEffect(() => {
    if (lines.length === 0) return;

    const activeLine = lines.find(
      (line) => currentTime >= line.start_time && currentTime < line.end_time
    );

    if (activeLine && activeLine.id !== activeLineId) {
      setActiveLineId(activeLine.id);
    }
  }, [currentTime, lines, activeLineId, setActiveLineId]);

  // Auto-scroll to active line
  useEffect(() => {
    if (!activeLineId) return;

    const el = lineRefs.current.get(activeLineId);
    if (el) {
      el.scrollIntoView({ behavior: "smooth", block: "center" });
    }
  }, [activeLineId]);

  // Handle line click — seek player to that line's start time
  const handleLineClick = useCallback(
    (line: TranscriptLine) => {
      requestSeek(line.start_time);
      setActiveLineId(line.id);
    },
    [requestSeek, setActiveLineId]
  );

  // Search matching
  const matchingLineIds = useMemo(() => {
    if (!debouncedSearch) return [];
    const query = debouncedSearch.toLowerCase();
    return lines
      .filter((line) => line.text.toLowerCase().includes(query))
      .map((line) => line.id);
  }, [debouncedSearch, lines]);

  // Navigate between matches
  const goToMatch = useCallback(
    (index: number) => {
      if (matchingLineIds.length === 0) return;
      const wrappedIndex = ((index % matchingLineIds.length) + matchingLineIds.length) % matchingLineIds.length;
      setCurrentMatchIndex(wrappedIndex);
      const lineId = matchingLineIds[wrappedIndex];
      const line = lines.find((l) => l.id === lineId);
      if (line) {
        requestSeek(line.start_time);
        setActiveLineId(line.id);
      }
    },
    [matchingLineIds, lines, requestSeek, setActiveLineId]
  );

  // Highlight matching text in a line
  const highlightText = (text: string, query: string) => {
    if (!query) return text;
    const regex = new RegExp(`(${query.replace(/[.*+?^${}()|[\]\\]/g, "\\$&")})`, "gi");
    const parts = text.split(regex);
    return parts.map((part, i) =>
      regex.test(part) ? (
        <mark key={i} className="bg-primary/20 text-foreground rounded-sm px-0.5">
          {part}
        </mark>
      ) : (
        part
      )
    );
  };

  // Group consecutive lines by speaker for visual clarity
  const getSpeakerColor = (speaker: string) => {
    const colors = [
      "text-indigo-600 dark:text-indigo-400",
      "text-emerald-600 dark:text-emerald-400",
      "text-amber-600 dark:text-amber-400",
      "text-rose-600 dark:text-rose-400",
      "text-cyan-600 dark:text-cyan-400",
    ];
    let hash = 0;
    for (let i = 0; i < speaker.length; i++) {
      hash = speaker.charCodeAt(i) + ((hash << 5) - hash);
    }
    return colors[Math.abs(hash) % colors.length];
  };

  return (
    <div className="flex flex-col h-full">
      {/* Search bar */}
      <div className="px-4 py-2 border-b">
        <div className="flex items-center gap-2">
          <Button
            variant="ghost"
            size="icon"
            className="h-7 w-7 shrink-0"
            onClick={() => setSearchOpen(!searchOpen)}
          >
            <Search className="h-3.5 w-3.5" />
          </Button>

          <AnimatePresence>
            {searchOpen && (
              <motion.div
                initial={{ width: 0, opacity: 0 }}
                animate={{ width: "100%", opacity: 1 }}
                exit={{ width: 0, opacity: 0 }}
                transition={{ duration: 0.15 }}
                className="flex items-center gap-1.5 flex-1 overflow-hidden"
              >
                <Input
                  value={searchQuery}
                  onChange={(e) => {
                    setSearchQuery(e.target.value);
                    setCurrentMatchIndex(0);
                  }}
                  placeholder="Search transcript..."
                  className="h-7 text-xs flex-1"
                  autoFocus
                />
                {matchingLineIds.length > 0 && (
                  <>
                    <span className="text-[10px] text-muted-foreground whitespace-nowrap">
                      {currentMatchIndex + 1}/{matchingLineIds.length}
                    </span>
                    <Button
                      variant="ghost"
                      size="icon"
                      className="h-6 w-6"
                      onClick={() => goToMatch(currentMatchIndex - 1)}
                    >
                      <ChevronUp className="h-3 w-3" />
                    </Button>
                    <Button
                      variant="ghost"
                      size="icon"
                      className="h-6 w-6"
                      onClick={() => goToMatch(currentMatchIndex + 1)}
                    >
                      <ChevronDown className="h-3 w-3" />
                    </Button>
                  </>
                )}
                <Button
                  variant="ghost"
                  size="icon"
                  className="h-6 w-6"
                  onClick={() => {
                    setSearchQuery("");
                    setSearchOpen(false);
                  }}
                >
                  <X className="h-3 w-3" />
                </Button>
              </motion.div>
            )}
          </AnimatePresence>

          {!searchOpen && (
            <span className="text-xs text-muted-foreground">
              {lines.length} line{lines.length !== 1 ? "s" : ""}
            </span>
          )}
        </div>
      </div>

      {/* Transcript lines */}
      <ScrollArea className="flex-1" ref={scrollRef}>
        <div className="p-4 space-y-0.5">
          {lines.map((line) => {
            const isActive = line.id === activeLineId;
            const isMatch = matchingLineIds.includes(line.id);

            return (
              <div
                key={line.id}
                ref={(el) => {
                  if (el) lineRefs.current.set(line.id, el);
                }}
                className={`group flex gap-3 px-3 py-2 rounded-md cursor-pointer transition-colors duration-150 ${
                  isActive
                    ? "bg-primary/8"
                    : isMatch
                    ? "bg-primary/5"
                    : "hover:bg-muted/50"
                }`}
                onClick={() => handleLineClick(line)}
              >
                {/* Timestamp */}
                <span className="text-[11px] text-muted-foreground font-mono w-[40px] shrink-0 pt-0.5">
                  {formatTimestamp(line.start_time)}
                </span>

                {/* Speaker + text */}
                <div className="flex-1 min-w-0">
                  <span className={`text-[11px] font-medium ${getSpeakerColor(line.speaker)}`}>
                    {line.speaker}
                  </span>
                  <p className="text-sm text-foreground/90 leading-relaxed mt-0.5">
                    {debouncedSearch
                      ? highlightText(line.text, debouncedSearch)
                      : line.text}
                  </p>
                </div>
              </div>
            );
          })}
        </div>
      </ScrollArea>
    </div>
  );
}
