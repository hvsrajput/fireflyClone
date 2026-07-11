"use client";

import { useState } from "react";
import { CheckCircle2, Circle, Plus, Trash2, Clock } from "lucide-react";
import { Tabs, TabsContent, TabsList, TabsTrigger } from "@/app/components/ui/tabs";
import { Checkbox } from "@/app/components/ui/checkbox";
import { Button } from "@/app/components/ui/button";
import { Input } from "@/app/components/ui/input";
import { ScrollArea } from "@/app/components/ui/scroll-area";
import { useCreateActionItem, useUpdateActionItem, useDeleteActionItem } from "@/lib/queries";
import { usePlayerStore } from "@/lib/store";
import type { MeetingDetail } from "@/lib/types";

interface SummaryPanelProps {
  meeting: MeetingDetail;
}

export function SummaryPanel({ meeting }: SummaryPanelProps) {
  const [newActionText, setNewActionText] = useState("");
  const createActionItem = useCreateActionItem(meeting.id);
  const updateActionItem = useUpdateActionItem(meeting.id);
  const deleteActionItem = useDeleteActionItem(meeting.id);
  const requestSeek = usePlayerStore((s) => s.requestSeek);

  const handleAddActionItem = () => {
    if (!newActionText.trim()) return;
    createActionItem.mutate(
      { text: newActionText.trim() },
      { onSuccess: () => setNewActionText("") }
    );
  };

  const formatTimestamp = (seconds: number) => {
    const m = Math.floor(seconds / 60);
    const s = Math.floor(seconds % 60);
    return `${m}:${s.toString().padStart(2, "0")}`;
  };

  const completedCount = meeting.action_items.filter((a) => a.is_complete).length;

  return (
    <Tabs defaultValue="summary" className="flex flex-col h-full">
      <TabsList className="mx-4 mt-2 w-auto">
        <TabsTrigger value="summary" className="text-xs">Summary</TabsTrigger>
        <TabsTrigger value="actions" className="text-xs">
          Action Items
          {meeting.action_items.length > 0 && (
            <span className="ml-1.5 text-[10px] text-muted-foreground">
              {completedCount}/{meeting.action_items.length}
            </span>
          )}
        </TabsTrigger>
        <TabsTrigger value="topics" className="text-xs">Key Topics</TabsTrigger>
      </TabsList>

      <ScrollArea className="flex-1">
        {/* Summary tab */}
        <TabsContent value="summary" className="px-4 py-3 mt-0">
          {meeting.summary ? (
            <p className="text-sm text-foreground/90 leading-relaxed">
              {meeting.summary.summary_text}
            </p>
          ) : (
            <p className="text-sm text-muted-foreground italic">
              No summary available for this meeting.
            </p>
          )}
        </TabsContent>

        {/* Action Items tab */}
        <TabsContent value="actions" className="px-4 py-3 mt-0 space-y-2">
          {/* Add new action item */}
          <div className="flex gap-2">
            <Input
              value={newActionText}
              onChange={(e) => setNewActionText(e.target.value)}
              placeholder="Add an action item..."
              className="text-sm h-8"
              onKeyDown={(e) => {
                if (e.key === "Enter") handleAddActionItem();
              }}
            />
            <Button
              size="sm"
              variant="outline"
              className="h-8 shrink-0"
              onClick={handleAddActionItem}
              disabled={!newActionText.trim() || createActionItem.isPending}
            >
              <Plus className="h-3 w-3" />
            </Button>
          </div>

          {/* Action items list */}
          <div className="space-y-1 mt-3">
            {meeting.action_items.map((item) => (
              <div
                key={item.id}
                className="group flex items-start gap-2.5 py-1.5 px-1 rounded hover:bg-muted/40 transition-colors"
              >
                <Checkbox
                  checked={item.is_complete}
                  onCheckedChange={(checked) => {
                    updateActionItem.mutate({
                      id: item.id,
                      is_complete: checked === true,
                    });
                  }}
                  className="mt-0.5"
                />
                <div className="flex-1 min-w-0">
                  <p
                    className={`text-sm leading-snug ${
                      item.is_complete ? "line-through text-muted-foreground" : "text-foreground"
                    }`}
                  >
                    {item.text}
                  </p>
                  {item.assignee && (
                    <span className="text-[11px] text-muted-foreground">{item.assignee}</span>
                  )}
                </div>
                <Button
                  variant="ghost"
                  size="icon"
                  className="h-6 w-6 opacity-0 group-hover:opacity-100 transition-opacity shrink-0"
                  onClick={() => deleteActionItem.mutate(item.id)}
                >
                  <Trash2 className="h-3 w-3 text-muted-foreground" />
                </Button>
              </div>
            ))}

            {meeting.action_items.length === 0 && (
              <p className="text-sm text-muted-foreground italic py-2">
                No action items yet.
              </p>
            )}
          </div>
        </TabsContent>

        {/* Key Topics tab */}
        <TabsContent value="topics" className="px-4 py-3 mt-0">
          <div className="space-y-1">
            {meeting.key_topics.map((topic) => (
              <button
                key={topic.id}
                onClick={() => {
                  if (topic.timestamp_ref !== null) {
                    requestSeek(topic.timestamp_ref);
                  }
                }}
                className="flex items-center gap-2.5 w-full text-left py-2 px-2 rounded hover:bg-muted/40 transition-colors group"
              >
                <div className="h-1.5 w-1.5 rounded-full bg-primary shrink-0" />
                <span className="text-sm text-foreground flex-1">{topic.title}</span>
                {topic.timestamp_ref !== null && (
                  <span className="text-[11px] text-muted-foreground font-mono flex items-center gap-1 opacity-0 group-hover:opacity-100 transition-opacity">
                    <Clock className="h-3 w-3" />
                    {formatTimestamp(topic.timestamp_ref)}
                  </span>
                )}
              </button>
            ))}

            {meeting.key_topics.length === 0 && (
              <p className="text-sm text-muted-foreground italic py-2">
                No key topics identified.
              </p>
            )}
          </div>
        </TabsContent>
      </ScrollArea>
    </Tabs>
  );
}
