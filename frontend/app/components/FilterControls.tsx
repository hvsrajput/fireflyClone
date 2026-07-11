"use client";

import { useState } from "react";
import { format } from "date-fns";
import { ArrowUpDown, Calendar as CalendarIcon, Check, Filter } from "lucide-react";
import { Button } from "@/app/components/ui/button";
import { Popover, PopoverContent, PopoverTrigger } from "@/app/components/ui/popover";
import { Calendar } from "@/app/components/ui/calendar";
import { Command, CommandEmpty, CommandGroup, CommandInput, CommandItem, CommandList } from "@/app/components/ui/command";
import { Checkbox } from "@/app/components/ui/checkbox";
import { Badge } from "@/app/components/ui/badge";
import { cn } from "@/lib/utils";
import type { Participant } from "@/lib/types";

interface FilterControlsProps {
  participants: Participant[];
  selectedParticipants: string[];
  onParticipantsChange: (names: string[]) => void;
  dateRange: { from?: Date; to?: Date };
  onDateRangeChange: (range: { from?: Date; to?: Date }) => void;
  sortOrder: "recent" | "oldest";
  onSortChange: (sort: "recent" | "oldest") => void;
  quickDateFilter: string;
  onQuickDateFilter: (filter: string) => void;
}

export function FilterControls({
  participants,
  selectedParticipants,
  onParticipantsChange,
  dateRange,
  onDateRangeChange,
  sortOrder,
  onSortChange,
  quickDateFilter,
  onQuickDateFilter,
}: FilterControlsProps) {
  const [participantOpen, setParticipantOpen] = useState(false);
  const [dateOpen, setDateOpen] = useState(false);

  const toggleParticipant = (name: string) => {
    if (selectedParticipants.includes(name)) {
      onParticipantsChange(selectedParticipants.filter((n) => n !== name));
    } else {
      onParticipantsChange([...selectedParticipants, name]);
    }
  };

  const quickFilters = [
    { label: "Today", value: "today" },
    { label: "This week", value: "week" },
    { label: "This month", value: "month" },
  ];

  return (
    <div className="flex flex-wrap items-center gap-2">
      {/* Quick date filters */}
      {quickFilters.map((filter) => (
        <Button
          key={filter.value}
          variant={quickDateFilter === filter.value ? "default" : "outline"}
          size="sm"
          className="h-7 text-xs"
          onClick={() =>
            onQuickDateFilter(quickDateFilter === filter.value ? "" : filter.value)
          }
        >
          {filter.label}
        </Button>
      ))}

      {/* Custom date range */}
      <Popover open={dateOpen} onOpenChange={setDateOpen}>
        <PopoverTrigger asChild>
          <Button variant="outline" size="sm" className="h-7 text-xs gap-1.5">
            <CalendarIcon className="h-3 w-3" />
            {dateRange.from
              ? dateRange.to
                ? `${format(dateRange.from, "MMM d")} – ${format(dateRange.to, "MMM d")}`
                : format(dateRange.from, "MMM d, yyyy")
              : "Custom range"}
          </Button>
        </PopoverTrigger>
        <PopoverContent className="w-auto p-0" align="start">
          <Calendar
            mode="range"
            selected={{ from: dateRange.from, to: dateRange.to }}
            onSelect={(range) => {
              onDateRangeChange({ from: range?.from, to: range?.to });
              if (range?.from && range?.to) {
                onQuickDateFilter("");
                setDateOpen(false);
              }
            }}
            numberOfMonths={1}
          />
        </PopoverContent>
      </Popover>

      {/* Participant filter */}
      <Popover open={participantOpen} onOpenChange={setParticipantOpen}>
        <PopoverTrigger asChild>
          <Button variant="outline" size="sm" className="h-7 text-xs gap-1.5">
            <Filter className="h-3 w-3" />
            Participants
            {selectedParticipants.length > 0 && (
              <Badge variant="secondary" className="ml-1 h-4 px-1 text-[10px]">
                {selectedParticipants.length}
              </Badge>
            )}
          </Button>
        </PopoverTrigger>
        <PopoverContent className="w-[220px] p-0" align="start">
          <Command>
            <CommandInput placeholder="Search participants..." className="text-xs" />
            <CommandList>
              <CommandEmpty>No participants found.</CommandEmpty>
              <CommandGroup>
                {participants.map((p) => (
                  <CommandItem
                    key={p.id}
                    onSelect={() => toggleParticipant(p.name)}
                    className="cursor-pointer"
                  >
                    <Checkbox
                      checked={selectedParticipants.includes(p.name)}
                      className="mr-2 h-3.5 w-3.5"
                    />
                    <span className="text-xs">{p.name}</span>
                    {selectedParticipants.includes(p.name) && (
                      <Check className="ml-auto h-3 w-3 text-primary" />
                    )}
                  </CommandItem>
                ))}
              </CommandGroup>
            </CommandList>
          </Command>
        </PopoverContent>
      </Popover>

      {/* Sort toggle */}
      <Button
        variant="outline"
        size="sm"
        className="h-7 text-xs gap-1.5"
        onClick={() => onSortChange(sortOrder === "recent" ? "oldest" : "recent")}
      >
        <ArrowUpDown className="h-3 w-3" />
        {sortOrder === "recent" ? "Newest" : "Oldest"}
      </Button>

      {/* Clear filters */}
      {(selectedParticipants.length > 0 || quickDateFilter || dateRange.from) && (
        <Button
          variant="ghost"
          size="sm"
          className="h-7 text-xs text-muted-foreground"
          onClick={() => {
            onParticipantsChange([]);
            onQuickDateFilter("");
            onDateRangeChange({});
          }}
        >
          Clear filters
        </Button>
      )}
    </div>
  );
}
