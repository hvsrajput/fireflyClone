"use client";

import { useState, useEffect } from "react";
import { useRouter } from "next/navigation";
import { FileText, MessageSquare } from "lucide-react";
import {
  CommandDialog,
  CommandInput,
  CommandList,
  CommandEmpty,
  CommandGroup,
  CommandItem,
} from "@/app/components/ui/command";
import { useGlobalSearch } from "@/lib/queries";
import { useDebounce } from "@/lib/hooks/use-debounce";

export function CommandSearch({
  open,
  onOpenChange,
}: {
  open: boolean;
  onOpenChange: (open: boolean) => void;
}) {
  const [query, setQuery] = useState("");
  const debouncedQuery = useDebounce(query, 300);
  const router = useRouter();
  const { data: results } = useGlobalSearch(debouncedQuery);

  // Reset query when dialog closes
  useEffect(() => {
    if (!open) setQuery("");
  }, [open]);

  return (
    <CommandDialog open={open} onOpenChange={onOpenChange} commandProps={{ shouldFilter: false }}>
      <CommandInput
        placeholder="Search meetings, transcripts..."
        value={query}
        onValueChange={setQuery}
      />
      <CommandList>
        <CommandEmpty>No results found.</CommandEmpty>

        {results?.meetings && results.meetings.length > 0 && (
          <CommandGroup heading="Meetings">
            {results.meetings.map((meeting) => (
              <CommandItem
                key={meeting.id}
                onSelect={() => {
                  router.push(`/meetings/${meeting.id}`);
                  onOpenChange(false);
                }}
                className="cursor-pointer"
              >
                <FileText className="mr-2 h-4 w-4 text-muted-foreground" />
                <span>{meeting.title}</span>
              </CommandItem>
            ))}
          </CommandGroup>
        )}

        {results?.transcript_matches && results.transcript_matches.length > 0 && (
          <CommandGroup heading="Transcript Matches">
            {results.transcript_matches.map((match) => (
              <CommandItem
                key={match.id}
                onSelect={() => {
                  router.push(`/meetings/${match.meeting_id}`);
                  onOpenChange(false);
                }}
                className="cursor-pointer"
              >
                <MessageSquare className="mr-2 h-4 w-4 text-muted-foreground" />
                <div className="flex flex-col">
                  <span className="text-xs text-muted-foreground">{match.speaker}</span>
                  <span className="text-sm line-clamp-1">{match.text}</span>
                </div>
              </CommandItem>
            ))}
          </CommandGroup>
        )}
      </CommandList>
    </CommandDialog>
  );
}
