"use client";

import { QueryClient } from "@tanstack/react-query";

/**
 * TanStack Query client with sensible defaults for the Fireflies clone.
 * - 60s stale time avoids unnecessary refetches on tab focus
 * - 2 retries for transient network failures
 */
export function makeQueryClient() {
  return new QueryClient({
    defaultOptions: {
      queries: {
        staleTime: 60 * 1000,
        retry: 2,
        refetchOnWindowFocus: false,
      },
    },
  });
}

let browserQueryClient: QueryClient | undefined;

export function getQueryClient() {
  if (typeof window === "undefined") {
    // Server: always create a new query client
    return makeQueryClient();
  }
  // Browser: reuse a single instance
  if (!browserQueryClient) {
    browserQueryClient = makeQueryClient();
  }
  return browserQueryClient;
}
