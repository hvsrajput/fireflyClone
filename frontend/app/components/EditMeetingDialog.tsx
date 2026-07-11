"use client";

import { useEffect } from "react";
import { useForm } from "react-hook-form";
import { zodResolver } from "@hookform/resolvers/zod";
import { z } from "zod";
import {
  Dialog,
  DialogContent,
  DialogHeader,
  DialogTitle,
} from "@/app/components/ui/dialog";
import { Input } from "@/app/components/ui/input";
import { Button } from "@/app/components/ui/button";
import { useUpdateMeeting } from "@/lib/queries";
import type { MeetingDetail } from "@/lib/types";

const editSchema = z.object({
  title: z.string().min(1, "Title is required").max(255),
  date: z.string().min(1, "Date is required"),
  duration_minutes: z.number().min(1),
});

type EditFormData = z.infer<typeof editSchema>;

interface EditMeetingDialogProps {
  meeting: MeetingDetail | null;
  open: boolean;
  onOpenChange: (open: boolean) => void;
}

export function EditMeetingDialog({ meeting, open, onOpenChange }: EditMeetingDialogProps) {
  const updateMeeting = useUpdateMeeting();

  const {
    register,
    handleSubmit,
    reset,
    formState: { errors },
  } = useForm<EditFormData>({
    resolver: zodResolver(editSchema),
  });

  // Pre-fill form when meeting data is available
  useEffect(() => {
    if (meeting) {
      reset({
        title: meeting.title,
        date: new Date(meeting.date).toISOString().slice(0, 16),
        duration_minutes: Math.round(meeting.duration_seconds / 60),
      });
    }
  }, [meeting, reset]);

  const onSubmit = (data: EditFormData) => {
    if (!meeting) return;

    updateMeeting.mutate(
      {
        id: meeting.id,
        title: data.title,
        date: new Date(data.date).toISOString(),
        duration_seconds: data.duration_minutes * 60,
      },
      {
        onSuccess: () => onOpenChange(false),
      }
    );
  };

  return (
    <Dialog open={open} onOpenChange={onOpenChange}>
      <DialogContent className="sm:max-w-[420px]">
        <DialogHeader>
          <DialogTitle>Edit Meeting</DialogTitle>
        </DialogHeader>

        <form onSubmit={handleSubmit(onSubmit)} className="space-y-4">
          <div>
            <label className="text-xs font-medium text-muted-foreground mb-1 block">
              Title
            </label>
            <Input {...register("title")} className="text-sm" />
            {errors.title && (
              <p className="text-xs text-destructive mt-1">{errors.title.message}</p>
            )}
          </div>

          <div className="grid grid-cols-2 gap-3">
            <div>
              <label className="text-xs font-medium text-muted-foreground mb-1 block">
                Date & Time
              </label>
              <Input type="datetime-local" {...register("date")} className="text-sm" />
            </div>
            <div>
              <label className="text-xs font-medium text-muted-foreground mb-1 block">
                Duration (min)
              </label>
              <Input type="number" {...register("duration_minutes", { valueAsNumber: true })} className="text-sm" min={1} />
            </div>
          </div>

          <div className="flex justify-end gap-2 pt-2">
            <Button type="button" variant="outline" size="sm" onClick={() => onOpenChange(false)}>
              Cancel
            </Button>
            <Button type="submit" size="sm" disabled={updateMeeting.isPending}>
              {updateMeeting.isPending ? "Saving..." : "Save Changes"}
            </Button>
          </div>
        </form>
      </DialogContent>
    </Dialog>
  );
}
