"use client";

import { useState, useMemo } from "react";
import { startOfDay, startOfWeek, startOfMonth } from "date-fns";
import { Plus, Radio } from "lucide-react";
import { Button } from "@/app/components/ui/button";
import { Skeleton } from "@/app/components/ui/skeleton";
import { MeetingCard } from "@/app/components/MeetingCard";
import { SearchBar } from "@/app/components/SearchBar";
import { FilterControls } from "@/app/components/FilterControls";
import { CreateMeetingDialog } from "@/app/components/CreateMeetingDialog";
import { useMeetings, useParticipants } from "@/lib/queries";
import { useDebounce } from "@/lib/hooks/use-debounce";
import { toast } from "sonner";
import type { MeetingFilters } from "@/lib/types";

export default function DashboardPage() {
  const [searchQuery, setSearchQuery] = useState("");
  const [selectedParticipants, setSelectedParticipants] = useState<string[]>([]);
  const [dateRange, setDateRange] = useState<{ from?: Date; to?: Date }>({});
  const [quickDateFilter, setQuickDateFilter] = useState("");
  const [sortOrder, setSortOrder] = useState<"recent" | "oldest">("recent");
  const [createOpen, setCreateOpen] = useState(false);

  const debouncedSearch = useDebounce(searchQuery, 300);

  // Calculate date filters from quick filter or custom range
  const dateFilters = useMemo(() => {
    if (quickDateFilter === "today") {
      const today = startOfDay(new Date());
      return { date_from: today.toISOString(), date_to: new Date().toISOString() };
    }
    if (quickDateFilter === "week") {
      const weekStart = startOfWeek(new Date(), { weekStartsOn: 1 });
      return { date_from: weekStart.toISOString(), date_to: new Date().toISOString() };
    }
    if (quickDateFilter === "month") {
      const monthStart = startOfMonth(new Date());
      return { date_from: monthStart.toISOString(), date_to: new Date().toISOString() };
    }
    if (dateRange.from) {
      return {
        date_from: dateRange.from.toISOString(),
        date_to: dateRange.to?.toISOString(),
      };
    }
    return {};
  }, [quickDateFilter, dateRange]);

  const filters: MeetingFilters = {
    q: debouncedSearch || undefined,
    participant: selectedParticipants.length > 0 ? selectedParticipants.join(",") : undefined,
    ...dateFilters,
    sort: sortOrder,
  };

  const { data, isLoading, error } = useMeetings(filters);
  const { data: participants = [] } = useParticipants();

  return (
    <div className="px-4 md:px-8 py-6 max-w-7xl mx-auto">
      {/* Header */}
      <div className="flex items-center justify-between mb-6">
        <div>
          <h1 className="text-xl font-semibold text-foreground">Meetings</h1>
          <p className="text-sm text-muted-foreground mt-0.5">
            {data ? `${data.total} meeting${data.total !== 1 ? "s" : ""}` : "Loading..."}
          </p>
        </div>
        <div className="flex items-center gap-2">
          {/* Coming Soon: Live transcription */}
          <Button
            variant="outline"
            size="sm"
            className="gap-1.5 text-muted-foreground"
            onClick={() => toast.info("Live transcription is coming soon!")}
          >
            <Radio className="h-3.5 w-3.5" />
            <span className="hidden sm:inline">Start Live</span>
          </Button>
          <Button size="sm" className="gap-1.5" onClick={() => setCreateOpen(true)}>
            <Plus className="h-3.5 w-3.5" />
            <span className="hidden sm:inline">New Meeting</span>
          </Button>
        </div>
      </div>

      {/* Search and filters */}
      <div className="space-y-3 mb-6">
        <SearchBar value={searchQuery} onChange={setSearchQuery} />
        <FilterControls
          participants={participants}
          selectedParticipants={selectedParticipants}
          onParticipantsChange={setSelectedParticipants}
          dateRange={dateRange}
          onDateRangeChange={setDateRange}
          sortOrder={sortOrder}
          onSortChange={setSortOrder}
          quickDateFilter={quickDateFilter}
          onQuickDateFilter={(f) => {
            setQuickDateFilter(f);
            if (f) setDateRange({});
          }}
        />
      </div>

      {/* Meetings grid */}
      {isLoading ? (
        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-4">
          {Array.from({ length: 6 }).map((_, i) => (
            <div key={i} className="rounded-lg border p-4 space-y-3">
              <Skeleton className="h-4 w-3/4" />
              <Skeleton className="h-3 w-1/2" />
              <Skeleton className="h-3 w-1/3" />
              <div className="flex gap-1">
                <Skeleton className="h-6 w-6 rounded-full" />
                <Skeleton className="h-6 w-6 rounded-full" />
                <Skeleton className="h-6 w-6 rounded-full" />
              </div>
            </div>
          ))}
        </div>
      ) : error ? (
        <div className="text-center py-12">
          <p className="text-sm text-destructive">Failed to load meetings. Is the backend running?</p>
          <p className="text-xs text-muted-foreground mt-1">
            Make sure the API server is running on port 8000
          </p>
        </div>
      ) : data && data.items.length > 0 ? (
        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-4">
          {data.items.map((meeting, i) => (
            <MeetingCard key={meeting.id} meeting={meeting} index={i} />
          ))}
        </div>
      ) : (
        <div className="text-center py-16">
          <p className="text-sm text-muted-foreground">No meetings found</p>
          <p className="text-xs text-muted-foreground mt-1">
            {debouncedSearch
              ? "Try a different search term"
              : "Create your first meeting to get started"}
          </p>
        </div>
      )}

      {/* Pagination info */}
      {data && data.total_pages > 1 && (
        <div className="flex justify-center mt-8">
          <p className="text-xs text-muted-foreground">
            Page {data.page} of {data.total_pages}
          </p>
        </div>
      )}

      {/* Create Meeting Dialog */}
      <CreateMeetingDialog open={createOpen} onOpenChange={setCreateOpen} />
    </div>
  );
}
