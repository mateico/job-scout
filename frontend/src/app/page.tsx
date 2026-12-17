"use client";

import { useState } from "react";

import { JobList } from "@/components/JobList";
import { SearchBox } from "@/components/SearchBox";
import { ApiError, searchJobs } from "@/lib/api";
import type { Job } from "@/lib/types";

export default function Home() {
  const [jobs, setJobs] = useState<Job[]>([]);
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [hasSearched, setHasSearched] = useState(false);

  async function handleSearch(query: string) {
    setIsLoading(true);
    setError(null);
    try {
      const result = await searchJobs(query);
      setJobs(result.jobs);
      setHasSearched(true);
    } catch (err) {
      const message = err instanceof ApiError ? err.message : "Something went wrong.";
      setError(message);
    } finally {
      setIsLoading(false);
    }
  }

  return (
    <main>
      <h1>job-scout</h1>
      <SearchBox onSearch={handleSearch} isLoading={isLoading} />
      {error ? <p role="alert">{error}</p> : null}
      {hasSearched && !error ? <JobList jobs={jobs} /> : null}
    </main>
  );
}
