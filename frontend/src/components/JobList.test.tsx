import { render, screen } from "@testing-library/react";
import { describe, expect, it } from "vitest";

import { JobList } from "./JobList";
import type { Job } from "@/lib/types";

const job: Job = {
  id: "fake-1",
  title: "Android Engineer 1",
  company: "Fake Co 1",
  location: "Remote",
  url: "https://example.com/jobs/fake-1",
  description: "A fake job.",
  source: "fake",
};

describe("JobList", () => {
  it("shows an empty state when there are no jobs", () => {
    render(<JobList jobs={[]} />);

    expect(screen.getByText(/no jobs found/i)).toBeInTheDocument();
  });

  it("renders a link per job with title, company and location", () => {
    render(<JobList jobs={[job]} />);

    const link = screen.getByRole("link", { name: job.title });
    expect(link).toHaveAttribute("href", job.url);
    expect(screen.getByText(/fake co 1/i)).toBeInTheDocument();
    expect(screen.getByText(/remote/i)).toBeInTheDocument();
  });
});
