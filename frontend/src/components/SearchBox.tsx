"use client";

import { useState } from "react";

interface SearchBoxProps {
  onSearch: (query: string) => void;
  isLoading?: boolean;
}

export function SearchBox({ onSearch, isLoading = false }: SearchBoxProps) {
  const [query, setQuery] = useState("");

  return (
    <form
      role="search"
      onSubmit={(event) => {
        event.preventDefault();
        const trimmed = query.trim();
        if (trimmed) {
          onSearch(trimmed);
        }
      }}
    >
      <label htmlFor="job-query">Search jobs</label>
      <input
        id="job-query"
        type="text"
        value={query}
        onChange={(event) => setQuery(event.target.value)}
        placeholder="e.g. android"
      />
      <button type="submit" disabled={isLoading || query.trim().length === 0}>
        {isLoading ? "Searching..." : "Search"}
      </button>
    </form>
  );
}
