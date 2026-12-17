export interface Job {
  id: string;
  title: string;
  company: string;
  location: string | null;
  url: string;
  description: string | null;
  source: string;
}

export interface SearchResponse {
  query: string;
  count: number;
  jobs: Job[];
}

export interface HealthResponse {
  status: string;
}
