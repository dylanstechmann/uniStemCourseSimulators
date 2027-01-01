import { act, fireEvent, render, screen } from "@testing-library/react";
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
  vi.useRealTimers();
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

  it("exports learner data via shared downloadTextFile with deferred URL revocation", async () => {
    const exportPayload = { user: { id: "user-1" }, enrollments: [] };
    vi.spyOn(api, "exportData").mockResolvedValue(exportPayload);
    const createObjectURL = vi.fn().mockReturnValue("blob:learner-export");
    const revokeObjectURL = vi.fn();
    const originalCreate = URL.createObjectURL;
    const originalRevoke = URL.revokeObjectURL;
    Object.defineProperty(URL, "createObjectURL", {
      configurable: true,
      value: createObjectURL,
    });
    Object.defineProperty(URL, "revokeObjectURL", {
      configurable: true,
      value: revokeObjectURL,
    });
    const clickSpy = vi
      .spyOn(HTMLAnchorElement.prototype, "click")
      .mockImplementation(() => {});

    try {
      render(<AccountPanel session={signedInSession} onSession={vi.fn()} />);
      vi.useFakeTimers();
      await act(async () => {
        fireEvent.click(
          screen.getByRole("button", { name: "Export learner data" }),
        );
        await Promise.resolve();
      });
      expect(createObjectURL).toHaveBeenCalledTimes(1);
      expect(clickSpy).toHaveBeenCalledTimes(1);
      expect(screen.getByRole("status")).toHaveTextContent(
        "Learner data exported. Keep the downloaded file private.",
      );
      expect(revokeObjectURL).not.toHaveBeenCalled();

      act(() => {
        vi.advanceTimersByTime(10_000);
      });
      expect(revokeObjectURL).toHaveBeenCalledWith("blob:learner-export");
    } finally {
      Object.defineProperty(URL, "createObjectURL", {
        configurable: true,
        value: originalCreate,
      });
      Object.defineProperty(URL, "revokeObjectURL", {
        configurable: true,
        value: originalRevoke,
      });
    }
  });

  it("surfaces an accessible error alert when URL.createObjectURL throws during learner data export", async () => {
    const exportPayload = { user: { id: "user-1" }, enrollments: [] };
    vi.spyOn(api, "exportData").mockResolvedValue(exportPayload);
    const warnSpy = vi.spyOn(console, "warn").mockImplementation(() => {});
    const originalCreate = URL.createObjectURL;
    Object.defineProperty(URL, "createObjectURL", {
      configurable: true,
      value: vi.fn(() => {
        throw new Error("Blob URL creation blocked");
      }),
    });

    try {
      render(<AccountPanel session={signedInSession} onSession={vi.fn()} />);
      await act(async () => {
        fireEvent.click(
          screen.getByRole("button", { name: "Export learner data" }),
        );
        await Promise.resolve();
      });

      expect(screen.getByRole("alert")).toHaveTextContent(
        "Unable to start the learner data download in this browser.",
      );
      expect(screen.queryByRole("status")).toBeNull();
      expect(warnSpy).toHaveBeenCalledWith(
        "Learner data export download failed (uni-stem-course-simulators-learner-data.json)",
        "Error",
      );
    } finally {
      Object.defineProperty(URL, "createObjectURL", {
        configurable: true,
        value: originalCreate,
      });
    }
  });

  it("clears previous success messages when a subsequent action fails", async () => {
    const user = userEvent.setup();
    vi.spyOn(api, "exportData").mockResolvedValue({ user: { id: "user-1" } });
    vi.spyOn(api, "logout").mockRejectedValueOnce(new Error("Logout failed"));
    const originalCreate = URL.createObjectURL;
    Object.defineProperty(URL, "createObjectURL", {
      configurable: true,
      value: vi.fn().mockReturnValue("blob:ok"),
    });
    vi.spyOn(HTMLAnchorElement.prototype, "click").mockImplementation(() => {});

    try {
      render(<AccountPanel session={signedInSession} onSession={vi.fn()} />);
      await user.click(
        screen.getByRole("button", { name: "Export learner data" }),
      );
      expect(await screen.findByRole("status")).toHaveTextContent(
        "Learner data exported.",
      );

      await user.click(screen.getByRole("button", { name: "Sign out" }));
      expect(await screen.findByRole("alert")).toHaveTextContent(
        "Logout failed",
      );
      expect(screen.queryByRole("status")).toBeNull();
    } finally {
      Object.defineProperty(URL, "createObjectURL", {
        configurable: true,
        value: originalCreate,
      });
    }
  });
});
