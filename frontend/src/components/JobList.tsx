import type { Job } from "@/lib/types";

interface JobListProps {
  jobs: Job[];
}

export function JobList({ jobs }: JobListProps) {
  if (jobs.length === 0) {
    return <p>No jobs found.</p>;
  }

  return (
    <ul>
      {jobs.map((job) => (
        <li key={job.id}>
          <a href={job.url} target="_blank" rel="noreferrer">
            {job.title}
          </a>{" "}
          — {job.company}
          {job.location ? ` (${job.location})` : null}
        </li>
      ))}
    </ul>
  );
}
