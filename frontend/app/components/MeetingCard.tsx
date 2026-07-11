"use client";

import Link from "next/link";
import { format } from "date-fns";
import { Clock, Users } from "lucide-react";
import { motion } from "motion/react";
import { Avatar, AvatarFallback } from "@/app/components/ui/avatar";
import type { MeetingListItem } from "@/lib/types";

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

// Subtle color palette for avatar initials (muted, not garish)
const avatarColors = [
  "bg-indigo-100 text-indigo-700 dark:bg-indigo-900/40 dark:text-indigo-300",
  "bg-emerald-100 text-emerald-700 dark:bg-emerald-900/40 dark:text-emerald-300",
  "bg-amber-100 text-amber-700 dark:bg-amber-900/40 dark:text-amber-300",
  "bg-rose-100 text-rose-700 dark:bg-rose-900/40 dark:text-rose-300",
  "bg-cyan-100 text-cyan-700 dark:bg-cyan-900/40 dark:text-cyan-300",
];

function getAvatarColor(name: string): string {
  let hash = 0;
  for (let i = 0; i < name.length; i++) {
    hash = name.charCodeAt(i) + ((hash << 5) - hash);
  }
  return avatarColors[Math.abs(hash) % avatarColors.length];
}

interface MeetingCardProps {
  meeting: MeetingListItem;
  index: number;
}

export function MeetingCard({ meeting, index }: MeetingCardProps) {
  return (
    <motion.div
      initial={{ opacity: 0, y: 12 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ duration: 0.2, delay: index * 0.04, ease: "easeOut" }}
    >
      <Link href={`/meetings/${meeting.id}`}>
        <article className="group rounded-lg border bg-card p-4 transition-colors duration-150 hover:border-primary/30 hover:bg-muted/30">
          {/* Title */}
          <h3 className="text-sm font-medium text-foreground line-clamp-2 mb-3 group-hover:text-primary transition-colors duration-150">
            {meeting.title}
          </h3>

          {/* Meta row */}
          <div className="flex items-center gap-3 text-xs text-muted-foreground mb-3">
            <span>{format(new Date(meeting.date), "MMM d, yyyy")}</span>
            <span className="flex items-center gap-1">
              <Clock className="h-3 w-3" />
              {formatDuration(meeting.duration_seconds)}
            </span>
          </div>

          {/* Participants */}
          {meeting.participants.length > 0 && (
            <div className="flex items-center gap-1.5">
              <div className="flex -space-x-1.5">
                {meeting.participants.slice(0, 4).map((p) => (
                  <Avatar key={p.id} className="h-6 w-6 border-2 border-card">
                    <AvatarFallback
                      className={`text-[9px] font-medium ${getAvatarColor(p.name)}`}
                    >
                      {getInitials(p.name)}
                    </AvatarFallback>
                  </Avatar>
                ))}
                {meeting.participants.length > 4 && (
                  <Avatar className="h-6 w-6 border-2 border-card">
                    <AvatarFallback className="text-[9px] bg-muted text-muted-foreground">
                      +{meeting.participants.length - 4}
                    </AvatarFallback>
                  </Avatar>
                )}
              </div>
              <span className="text-[11px] text-muted-foreground">
                {meeting.participants.length} participant{meeting.participants.length !== 1 ? "s" : ""}
              </span>
            </div>
          )}
        </article>
      </Link>
    </motion.div>
  );
}
