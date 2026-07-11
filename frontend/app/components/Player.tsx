"use client";

/**
 * Waveform audio player using wavesurfer.js.
 *
 * Bidirectional sync with the Zustand store:
 * - Player writes currentTime on timeupdate → TranscriptPanel reads it
 * - TranscriptPanel writes seekTo → Player reads and seeks
 *
 * Since we don't have real meeting audio, we generate a silent audio blob
 * matching the meeting duration. The waveform renders mock peaks for visual fidelity.
 */

import { useRef, useEffect, useCallback, useMemo, useState } from "react";
import { Play, Pause } from "lucide-react";
import { Button } from "@/app/components/ui/button";
import {
  Select,
  SelectContent,
  SelectItem,
  SelectTrigger,
  SelectValue,
} from "@/app/components/ui/select";
import { usePlayerStore } from "@/lib/store";

// Generate a silent WAV blob of a given duration
function createSilentWav(durationSeconds: number): Blob {
  const sampleRate = 8000; // Low sample rate for small file
  const numSamples = Math.floor(sampleRate * Math.min(durationSeconds, 300)); // Cap at 5 min for memory
  const dataSize = numSamples * 2; // 16-bit samples
  const buffer = new ArrayBuffer(44 + dataSize);
  const view = new DataView(buffer);

  // WAV header
  const writeString = (offset: number, str: string) => {
    for (let i = 0; i < str.length; i++) view.setUint8(offset + i, str.charCodeAt(i));
  };
  writeString(0, "RIFF");
  view.setUint32(4, 36 + dataSize, true);
  writeString(8, "WAVE");
  writeString(12, "fmt ");
  view.setUint32(16, 16, true);
  view.setUint16(20, 1, true); // PCM
  view.setUint16(22, 1, true); // Mono
  view.setUint32(24, sampleRate, true);
  view.setUint32(28, sampleRate * 2, true);
  view.setUint16(32, 2, true);
  view.setUint16(34, 16, true);
  writeString(36, "data");
  view.setUint32(40, dataSize, true);
  // Data is all zeros (silence) by default

  return new Blob([buffer], { type: "audio/wav" });
}

interface PlayerProps {
  durationSeconds: number;
}

export function Player({ durationSeconds }: PlayerProps) {
  const containerRef = useRef<HTMLDivElement>(null);
  const wavesurferRef = useRef<import("wavesurfer.js").default | null>(null);
  const [ready, setReady] = useState(false);

  const {
    isPlaying,
    playbackRate,
    seekTo,
    seekVersion,
    setCurrentTime,
    setIsPlaying,
    setPlaybackRate,
    clearSeek,
  } = usePlayerStore();

  // Generate audio URL once
  const audioUrl = useMemo(() => {
    const blob = createSilentWav(durationSeconds);
    return URL.createObjectURL(blob);
  }, [durationSeconds]);

  // Initialize wavesurfer
  useEffect(() => {
    if (!containerRef.current) return;

    let ws: import("wavesurfer.js").default | null = null;

    const initWavesurfer = async () => {
      const WaveSurfer = (await import("wavesurfer.js")).default;

      // Generate mock peaks for visual fidelity (random-ish bars)
      const numPeaks = 200;
      const peaks = Array.from({ length: numPeaks }, (_, i) => {
        // Create a somewhat realistic waveform shape
        const base = 0.3 + Math.random() * 0.4;
        const envelope = Math.sin((i / numPeaks) * Math.PI) * 0.3;
        return Math.min(1, base + envelope);
      });

      ws = WaveSurfer.create({
        container: containerRef.current!,
        height: 48,
        barWidth: 2,
        barGap: 1.5,
        barRadius: 1,
        cursorWidth: 1,
        cursorColor: "var(--color-primary)",
        waveColor: "var(--color-waveform)",
        progressColor: "var(--color-waveform-progress)",
        url: audioUrl,
        peaks: [peaks],
        duration: durationSeconds,
        normalize: false,
      });

      ws.on("ready", () => setReady(true));
      ws.on("play", () => setIsPlaying(true));
      ws.on("pause", () => setIsPlaying(false));
      ws.on("timeupdate", (time) => setCurrentTime(time));

      wavesurferRef.current = ws;
    };

    initWavesurfer();

    return () => {
      ws?.destroy();
      wavesurferRef.current = null;
    };
  // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [audioUrl, durationSeconds]);

  // Handle seek requests from transcript clicks
  useEffect(() => {
    if (seekTo !== null && wavesurferRef.current && ready) {
      wavesurferRef.current.setTime(seekTo);
      clearSeek();
    }
  }, [seekTo, seekVersion, ready, clearSeek]);

  // Handle playback rate changes
  useEffect(() => {
    if (wavesurferRef.current && ready) {
      wavesurferRef.current.setPlaybackRate(playbackRate);
    }
  }, [playbackRate, ready]);

  const togglePlay = useCallback(() => {
    wavesurferRef.current?.playPause();
  }, []);

  const formatTime = (seconds: number) => {
    const m = Math.floor(seconds / 60);
    const s = Math.floor(seconds % 60);
    return `${m}:${s.toString().padStart(2, "0")}`;
  };

  const currentTime = usePlayerStore((s) => s.currentTime);

  return (
    <div className="border rounded-lg p-3 bg-card">
      <div className="flex items-center gap-3">
        {/* Play/Pause */}
        <Button
          variant="ghost"
          size="icon"
          className="h-9 w-9 shrink-0"
          onClick={togglePlay}
          disabled={!ready}
        >
          {isPlaying ? (
            <Pause className="h-4 w-4" />
          ) : (
            <Play className="h-4 w-4 ml-0.5" />
          )}
        </Button>

        {/* Waveform */}
        <div ref={containerRef} className="flex-1 min-w-0" />

        {/* Time display */}
        <span className="text-xs text-muted-foreground font-mono shrink-0 w-[80px] text-right">
          {formatTime(currentTime)} / {formatTime(durationSeconds)}
        </span>

        {/* Playback speed */}
        <Select
          value={String(playbackRate)}
          onValueChange={(val) => setPlaybackRate(parseFloat(val))}
        >
          <SelectTrigger className="w-[70px] h-8 text-xs">
            <SelectValue />
          </SelectTrigger>
          <SelectContent>
            <SelectItem value="0.75">0.75x</SelectItem>
            <SelectItem value="1">1x</SelectItem>
            <SelectItem value="1.25">1.25x</SelectItem>
            <SelectItem value="1.5">1.5x</SelectItem>
            <SelectItem value="2">2x</SelectItem>
          </SelectContent>
        </Select>
      </div>
    </div>
  );
}
