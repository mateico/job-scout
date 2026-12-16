import { afterEach, describe, expect, it, vi } from "vitest";

import { ApiError, searchJobs } from "./api";
import type { SearchResponse } from "./types";

describe("searchJobs", () => {
  afterEach(() => {
    vi.unstubAllGlobals();
  });

  it("fetches and returns the parsed search response", async () => {
    const body: SearchResponse = { query: "android", count: 1, jobs: [] };
    const fetchMock = vi.fn().mockResolvedValue({
      ok: true,
      json: () => Promise.resolve(body),
    });
    vi.stubGlobal("fetch", fetchMock);

    const result = await searchJobs("android");

    expect(result).toEqual(body);
    expect(fetchMock).toHaveBeenCalledWith(expect.stringContaining("/search?q=android"));
  });

  it("throws ApiError when the response is not ok", async () => {
    vi.stubGlobal(
      "fetch",
      vi.fn().mockResolvedValue({ ok: false, status: 503, json: () => Promise.resolve({}) }),
    );

    await expect(searchJobs("android")).rejects.toBeInstanceOf(ApiError);
  });
});
