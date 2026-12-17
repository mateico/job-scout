import { render, screen } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { describe, expect, it, vi } from "vitest";

import { SearchBox } from "./SearchBox";

describe("SearchBox", () => {
  it("disables the submit button until a query is typed", async () => {
    const user = userEvent.setup();
    render(<SearchBox onSearch={vi.fn()} />);

    expect(screen.getByRole("button", { name: /search/i })).toBeDisabled();

    await user.type(screen.getByLabelText(/search jobs/i), "android");

    expect(screen.getByRole("button", { name: /search/i })).toBeEnabled();
  });

  it("calls onSearch with the trimmed query on submit", async () => {
    const user = userEvent.setup();
    const onSearch = vi.fn();
    render(<SearchBox onSearch={onSearch} />);

    await user.type(screen.getByLabelText(/search jobs/i), "  android  ");
    await user.click(screen.getByRole("button", { name: /search/i }));

    expect(onSearch).toHaveBeenCalledWith("android");
  });

  it("shows a loading state and disables the button while searching", () => {
    render(<SearchBox onSearch={vi.fn()} isLoading />);

    expect(screen.getByRole("button", { name: /searching/i })).toBeDisabled();
  });
});
