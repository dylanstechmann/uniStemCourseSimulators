import { render, screen } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { afterEach, describe, expect, it, vi } from "vitest";
import { api } from "../api";
import {
  PINNED_TRACKS_STORAGE_KEY,
  readPinnedTrackIds,
  writePinnedTrackIds,
} from "../pinnedTracks";
import type { Session } from "../types";
import { AccountPanel } from "./AccountPanel";

afterEach(() => {
  vi.restoreAllMocks();
  try {
    window.localStorage.clear();
  } catch {
    // Ignore storage cleanup errors.
  }
});

describe("AccountPanel browser-local storage isolation and disclosure", () => {
  const signedInSession: Session = {
    user: { id: "user-1", email: "learner@example.org", is_guest: false },
    csrf_token: "csrf-1",
  };

  it("discloses browser-local storage and exclusion from server-side learner exports", () => {
    render(<AccountPanel session={signedInSession} onSession={vi.fn()} />);

    expect(
      screen.getByText(
        /Browser-local preferences.*pinned target tracks.*excluded from server-side learner exports/i,
      ),
    ).toBeInTheDocument();
    expect(
      screen.getByText(
        /Display preferences and pinned target tracks are stored only in this browser/i,
      ),
    ).toBeInTheDocument();
  });

  it("clears pinned tracks on sign out via callback or direct storage fallback", async () => {
    const user = userEvent.setup();
    vi.spyOn(api, "logout").mockResolvedValue({ ok: true } as never);
    vi.spyOn(api, "session").mockResolvedValue({
      user: null,
      csrf_token: null,
    });

    const onClearPinnedTracks = vi.fn();
    const onSession = vi.fn();
    const { rerender } = render(
      <AccountPanel
        session={signedInSession}
        onSession={onSession}
        onClearPinnedTracks={onClearPinnedTracks}
      />,
    );

    await user.click(screen.getByRole("button", { name: "Sign out" }));
    expect(onClearPinnedTracks).toHaveBeenCalledTimes(1);
    expect(onSession).toHaveBeenCalledWith({ user: null, csrf_token: null });

    // Without callback, falls back to clearPinnedTrackIds()
    writePinnedTrackIds(["track-a"]);
    expect(readPinnedTrackIds()).toEqual(["track-a"]);
    rerender(<AccountPanel session={signedInSession} onSession={onSession} />);
    await user.click(screen.getByRole("button", { name: "Sign out" }));
    expect(window.localStorage.getItem(PINNED_TRACKS_STORAGE_KEY)).toBeNull();
  });

  it("clears pinned tracks when deleting account and saved data", async () => {
    const user = userEvent.setup();
    vi.spyOn(api, "deleteLearner").mockResolvedValue({ ok: true } as never);
    vi.spyOn(api, "session").mockResolvedValue({
      user: null,
      csrf_token: null,
    });

    const onClearPinnedTracks = vi.fn();
    const onSession = vi.fn();
    const { rerender } = render(
      <AccountPanel
        session={signedInSession}
        onSession={onSession}
        onClearPinnedTracks={onClearPinnedTracks}
      />,
    );

    await user.type(screen.getByLabelText("Type DELETE to confirm"), "DELETE");
    await user.click(
      screen.getByRole("button", { name: "Delete account and saved data" }),
    );
    expect(onClearPinnedTracks).toHaveBeenCalledTimes(1);

    // Direct storage fallback when callback is omitted
    writePinnedTrackIds(["track-b"]);
    rerender(<AccountPanel session={signedInSession} onSession={onSession} />);
    await user.type(screen.getByLabelText("Type DELETE to confirm"), "DELETE");
    await user.click(
      screen.getByRole("button", { name: "Delete account and saved data" }),
    );
    expect(window.localStorage.getItem(PINNED_TRACKS_STORAGE_KEY)).toBeNull();
  });
});
