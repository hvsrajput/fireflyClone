"use client";

import { useState } from "react";
import { useForm } from "react-hook-form";
import { zodResolver } from "@hookform/resolvers/zod";
import { z } from "zod";
import { Upload, FileText, Edit3 } from "lucide-react";
import { useDropzone } from "react-dropzone";
import {
  Dialog,
  DialogContent,
  DialogHeader,
  DialogTitle,
} from "@/app/components/ui/dialog";
import { Tabs, TabsContent, TabsList, TabsTrigger } from "@/app/components/ui/tabs";
import { Input } from "@/app/components/ui/input";
import { Textarea } from "@/app/components/ui/textarea";
import { Button } from "@/app/components/ui/button";
import { useCreateMeeting } from "@/lib/queries";

const meetingSchema = z.object({
  title: z.string().min(1, "Title is required").max(255),
  date: z.string().min(1, "Date is required"),
  duration_minutes: z.number().min(1, "Duration must be at least 1 minute"),
  participants: z.string(),
});

type MeetingFormData = z.infer<typeof meetingSchema>;

interface CreateMeetingDialogProps {
  open: boolean;
  onOpenChange: (open: boolean) => void;
}

export function CreateMeetingDialog({ open, onOpenChange }: CreateMeetingDialogProps) {
  const [tab, setTab] = useState("manual");
  const [pasteText, setPasteText] = useState("");
  const [uploadedText, setUploadedText] = useState("");
  const [uploadedFile, setUploadedFile] = useState<string>("");
  const createMeeting = useCreateMeeting();

  const {
    register,
    handleSubmit,
    reset,
    formState: { errors },
  } = useForm<MeetingFormData>({
    resolver: zodResolver(meetingSchema),
    defaultValues: {
      title: "",
      date: new Date().toISOString().slice(0, 16),
      duration_minutes: 30,
      participants: "",
    },
  });

  const { getRootProps, getInputProps, isDragActive } = useDropzone({
    accept: {
      "text/plain": [".txt"],
      "text/vtt": [".vtt"],
      "application/json": [".json"],
    },
    maxFiles: 1,
    onDrop: async (files) => {
      if (files[0]) {
        const text = await files[0].text();
        setUploadedText(text);
        setUploadedFile(files[0].name);
      }
    },
  });

  const onSubmit = (data: MeetingFormData) => {
    const participantNames = data.participants
      .split(",")
      .map((s) => s.trim())
      .filter(Boolean);

    let transcriptText: string | undefined;
    if (tab === "paste" && pasteText) {
      transcriptText = pasteText;
    } else if (tab === "upload" && uploadedText) {
      transcriptText = uploadedText;
    }

    createMeeting.mutate(
      {
        title: data.title,
        date: new Date(data.date).toISOString(),
        duration_seconds: data.duration_minutes * 60,
        participants: participantNames.map((name) => ({ name })),
        transcript_text: transcriptText,
      },
      {
        onSuccess: () => {
          reset();
          setPasteText("");
          setUploadedText("");
          setUploadedFile("");
          onOpenChange(false);
        },
      }
    );
  };

  return (
    <Dialog open={open} onOpenChange={onOpenChange}>
      <DialogContent className="sm:max-w-[520px]">
        <DialogHeader>
          <DialogTitle>New Meeting</DialogTitle>
        </DialogHeader>

        <form onSubmit={handleSubmit(onSubmit)} className="space-y-4">
          {/* Common fields */}
          <div className="space-y-3">
            <div>
              <label className="text-xs font-medium text-muted-foreground mb-1 block">
                Title
              </label>
              <Input
                {...register("title")}
                placeholder="e.g. Sprint Planning — Q3 Features"
                className="text-sm"
              />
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
                {errors.date && (
                  <p className="text-xs text-destructive mt-1">{errors.date.message}</p>
                )}
              </div>
              <div>
                <label className="text-xs font-medium text-muted-foreground mb-1 block">
                  Duration (minutes)
                </label>
                <Input
                  type="number"
                  {...register("duration_minutes", { valueAsNumber: true })}
                  className="text-sm"
                  min={1}
                />
                {errors.duration_minutes && (
                  <p className="text-xs text-destructive mt-1">
                    {errors.duration_minutes.message}
                  </p>
                )}
              </div>
            </div>

            <div>
              <label className="text-xs font-medium text-muted-foreground mb-1 block">
                Participants (comma-separated)
              </label>
              <Input
                {...register("participants")}
                placeholder="e.g. Harshvardhan Singh, Marcus Johnson"
                className="text-sm"
              />
            </div>
          </div>

          {/* Transcript input tabs */}
          <Tabs value={tab} onValueChange={setTab} className="mt-4">
            <TabsList className="w-full">
              <TabsTrigger value="upload" className="flex-1 gap-1.5 text-xs">
                <Upload className="h-3 w-3" />
                Upload
              </TabsTrigger>
              <TabsTrigger value="paste" className="flex-1 gap-1.5 text-xs">
                <FileText className="h-3 w-3" />
                Paste
              </TabsTrigger>
              <TabsTrigger value="manual" className="flex-1 gap-1.5 text-xs">
                <Edit3 className="h-3 w-3" />
                Manual
              </TabsTrigger>
            </TabsList>

            <TabsContent value="upload" className="mt-3">
              <div
                {...getRootProps()}
                className={`border-2 border-dashed rounded-lg p-6 text-center cursor-pointer transition-colors ${
                  isDragActive ? "border-primary bg-primary/5" : "border-border hover:border-primary/40"
                }`}
              >
                <input {...getInputProps()} />
                {uploadedFile ? (
                  <p className="text-sm text-foreground">{uploadedFile}</p>
                ) : (
                  <>
                    <Upload className="h-6 w-6 mx-auto mb-2 text-muted-foreground" />
                    <p className="text-sm text-muted-foreground">
                      Drop a .txt, .vtt, or .json file here
                    </p>
                    <p className="text-xs text-muted-foreground mt-1">
                      or click to browse
                    </p>
                  </>
                )}
              </div>
            </TabsContent>

            <TabsContent value="paste" className="mt-3">
              <Textarea
                value={pasteText}
                onChange={(e) => setPasteText(e.target.value)}
                placeholder={"Speaker: Hello everyone...\nSpeaker 2: Hi there..."}
                className="min-h-[120px] text-sm font-mono"
              />
              <p className="text-xs text-muted-foreground mt-1">
                Format: &quot;Speaker: text&quot; per line
              </p>
            </TabsContent>

            <TabsContent value="manual" className="mt-3">
              <p className="text-xs text-muted-foreground">
                Create the meeting without a transcript. You can add content later.
              </p>
            </TabsContent>
          </Tabs>

          {/* Submit */}
          <div className="flex justify-end gap-2 pt-2">
            <Button type="button" variant="outline" size="sm" onClick={() => onOpenChange(false)}>
              Cancel
            </Button>
            <Button type="submit" size="sm" disabled={createMeeting.isPending}>
              {createMeeting.isPending ? "Creating..." : "Create Meeting"}
            </Button>
          </div>
        </form>
      </DialogContent>
    </Dialog>
  );
}
