"use client";

import { useState } from "react";
import { useParams, useRouter } from "next/navigation";
import { format } from "date-fns";
import { ArrowLeft, Clock, Edit2, Trash2, Download, Users } from "lucide-react";
import Link from "next/link";
import { Button } from "@/app/components/ui/button";
import { Skeleton } from "@/app/components/ui/skeleton";
import { Avatar, AvatarFallback } from "@/app/components/ui/avatar";
import {
  DropdownMenu,
  DropdownMenuContent,
  DropdownMenuItem,
  DropdownMenuTrigger,
} from "@/app/components/ui/dropdown-menu";
import { Separator } from "@/app/components/ui/separator";
import { Player } from "@/app/components/Player";
import { TranscriptPanel } from "@/app/components/TranscriptPanel";
import { SummaryPanel } from "@/app/components/SummaryPanel";
import { EditMeetingDialog } from "@/app/components/EditMeetingDialog";
import { DeleteMeetingDialog } from "@/app/components/DeleteMeetingDialog";
import { useMeeting } from "@/lib/queries";

function formatDuration(seconds: number): string {
  const mins = Math.floor(seconds / 60);
  if (mins < 60) return `${mins} min`;
  const hrs = Math.floor(mins / 60);
  const remainingMins = mins % 60;
  return remainingMins > 0 ? `${hrs}h ${remainingMins}m` : `${hrs}h`;
}

function getInitials(name: string): string {
  return name
    .split(" ")
    .map((n) => n[0])
    .join("")
    .toUpperCase()
    .slice(0, 2);
}

export default function MeetingDetailPage() {
  const params = useParams();
  const router = useRouter();
  const meetingId = Number(params.id);
  const { data: meeting, isLoading, error } = useMeeting(meetingId);
  const [editOpen, setEditOpen] = useState(false);
  const [deleteOpen, setDeleteOpen] = useState(false);

  // Export meeting as text
  const handleExport = (format: "txt" | "md") => {
    if (!meeting) return;

    let content = "";
    if (format === "md") {
      content += `# ${meeting.title}\n\n`;
      content += `**Date:** ${new Date(meeting.date).toLocaleDateString()}\n`;
      content += `**Duration:** ${formatDuration(meeting.duration_seconds)}\n`;
      content += `**Participants:** ${meeting.participants.map((p) => p.name).join(", ")}\n\n`;

      if (meeting.summary) {
        content += `## Summary\n\n${meeting.summary.summary_text}\n\n`;
      }

      if (meeting.action_items.length > 0) {
        content += `## Action Items\n\n`;
        meeting.action_items.forEach((item) => {
          content += `- [${item.is_complete ? "x" : " "}] ${item.text}`;
          if (item.assignee) content += ` (${item.assignee})`;
          content += "\n";
        });
        content += "\n";
      }

      content += `## Transcript\n\n`;
      meeting.transcript_lines.forEach((line) => {
        const mins = Math.floor(line.start_time / 60);
        const secs = Math.floor(line.start_time % 60);
        content += `**${line.speaker}** [${mins}:${secs.toString().padStart(2, "0")}]: ${line.text}\n\n`;
      });
    } else {
      content += `${meeting.title}\n${"=".repeat(meeting.title.length)}\n\n`;
      content += `Date: ${new Date(meeting.date).toLocaleDateString()}\n`;
      content += `Duration: ${formatDuration(meeting.duration_seconds)}\n`;
      content += `Participants: ${meeting.participants.map((p) => p.name).join(", ")}\n\n`;

      if (meeting.summary) {
        content += `Summary\n-------\n${meeting.summary.summary_text}\n\n`;
      }

      content += `Transcript\n----------\n`;
      meeting.transcript_lines.forEach((line) => {
        const mins = Math.floor(line.start_time / 60);
        const secs = Math.floor(line.start_time % 60);
        content += `[${mins}:${secs.toString().padStart(2, "0")}] ${line.speaker}: ${line.text}\n`;
      });
    }

    const blob = new Blob([content], { type: "text/plain" });
    const url = URL.createObjectURL(blob);
    const a = document.createElement("a");
    a.href = url;
    a.download = `${meeting.title.replace(/[^a-z0-9]/gi, "_").toLowerCase()}.${format}`;
    a.click();
    URL.revokeObjectURL(url);
  };

  if (isLoading) {
    return (
      <div className="p-6 max-w-7xl mx-auto space-y-4">
        <Skeleton className="h-6 w-64" />
        <Skeleton className="h-4 w-48" />
        <Skeleton className="h-16 w-full" />
        <div className="grid grid-cols-1 lg:grid-cols-2 gap-4 mt-4">
          <Skeleton className="h-96" />
          <Skeleton className="h-96" />
        </div>
      </div>
    );
  }

  if (error || !meeting) {
    return (
      <div className="flex flex-col items-center justify-center h-full py-20">
        <p className="text-sm text-destructive">Meeting not found</p>
        <Link href="/" className="text-sm text-primary mt-2 hover:underline">
          ← Back to meetings
        </Link>
      </div>
    );
  }

  return (
    <div className="flex flex-col h-full">
      {/* Header */}
      <div className="px-4 md:px-6 py-4 border-b bg-card">
        <div className="max-w-7xl mx-auto">
          <div className="flex items-center justify-between mb-2">
            <Link
              href="/"
              className="flex items-center gap-1 text-xs text-muted-foreground hover:text-foreground transition-colors"
            >
              <ArrowLeft className="h-3 w-3" />
              Meetings
            </Link>

            <div className="flex items-center gap-1">
              {/* Export */}
              <DropdownMenu>
                <DropdownMenuTrigger asChild>
                  <Button variant="ghost" size="sm" className="h-7 text-xs gap-1">
                    <Download className="h-3 w-3" />
                    Export
                  </Button>
                </DropdownMenuTrigger>
                <DropdownMenuContent align="end">
                  <DropdownMenuItem onClick={() => handleExport("md")}>
                    Export as Markdown
                  </DropdownMenuItem>
                  <DropdownMenuItem onClick={() => handleExport("txt")}>
                    Export as Text
                  </DropdownMenuItem>
                </DropdownMenuContent>
              </DropdownMenu>

              {/* Edit */}
              <Button variant="ghost" size="sm" className="h-7 text-xs gap-1" onClick={() => setEditOpen(true)}>
                <Edit2 className="h-3 w-3" />
                Edit
              </Button>

              {/* Delete */}
              <Button
                variant="ghost"
                size="sm"
                className="h-7 text-xs gap-1 text-destructive hover:text-destructive"
                onClick={() => setDeleteOpen(true)}
              >
                <Trash2 className="h-3 w-3" />
              </Button>
            </div>
          </div>

          <h1 className="text-lg font-semibold text-foreground">{meeting.title}</h1>

          <div className="flex items-center gap-4 mt-1.5 text-xs text-muted-foreground">
            <span>{format(new Date(meeting.date), "EEEE, MMMM d, yyyy 'at' h:mm a")}</span>
            <span className="flex items-center gap-1">
              <Clock className="h-3 w-3" />
              {formatDuration(meeting.duration_seconds)}
            </span>
            <span className="flex items-center gap-1">
              <Users className="h-3 w-3" />
              {meeting.participants.length} participants
            </span>
          </div>

          {/* Participant avatars */}
          <div className="flex items-center gap-1.5 mt-2">
            {meeting.participants.map((p) => (
              <Avatar key={p.id} className="h-6 w-6">
                <AvatarFallback className="text-[9px] bg-muted text-muted-foreground">
                  {getInitials(p.name)}
                </AvatarFallback>
              </Avatar>
            ))}
          </div>
        </div>
      </div>

      {/* Player */}
      <div className="px-4 md:px-6 py-3 max-w-7xl mx-auto w-full">
        <Player durationSeconds={meeting.duration_seconds} />
      </div>

      {/* Two-column: Transcript + Summary/Actions/Topics */}
      <div className="flex-1 flex flex-col lg:flex-row overflow-hidden px-4 md:px-6 pb-4 gap-4 max-w-7xl mx-auto w-full">
        {/* Transcript panel */}
        <div className="flex-1 min-h-[300px] lg:min-h-0 border rounded-lg overflow-hidden bg-card">
          <TranscriptPanel lines={meeting.transcript_lines} />
        </div>

        {/* Summary / Action Items / Key Topics */}
        <div className="w-full lg:w-[380px] shrink-0 border rounded-lg overflow-hidden bg-card min-h-[300px] lg:min-h-0">
          <SummaryPanel meeting={meeting} />
        </div>
      </div>

      {/* Dialogs */}
      <EditMeetingDialog meeting={meeting} open={editOpen} onOpenChange={setEditOpen} />
      <DeleteMeetingDialog
        meetingId={meeting.id}
        meetingTitle={meeting.title}
        open={deleteOpen}
        onOpenChange={setDeleteOpen}
        onDeleted={() => router.push("/")}
      />
    </div>
  );
}
