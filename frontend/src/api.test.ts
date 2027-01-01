import { describe, expect, it, vi } from "vitest";
import { api, ApiError, isAbortError } from "./api";

describe("API session and ownership boundaries", () => {
  it("uses cookie credentials and CSRF token for a saved learner mutation", async () => {
    const fetchMock = vi
      .fn()
      .mockResolvedValueOnce(
        new Response(
          JSON.stringify({
            user: { id: "guest", email: null, is_guest: true },
            csrf_token: "test-csrf-value",
          }),
          { status: 200 },
        ),
      )
      .mockResolvedValueOnce(
        new Response(
          JSON.stringify({
            course_id: "cell-biology",
            content_version: "0.1",
            created_at: "2026-10-05",
          }),
          { status: 201 },
        ),
      );
    vi.stubGlobal("fetch", fetchMock);
    await api.session();
    await api.enroll("cell-biology");
    expect(fetchMock).toHaveBeenLastCalledWith(
      "/api/v1/enrollments",
      expect.objectContaining({
        method: "POST",
        credentials: "include",
        headers: expect.objectContaining({ "X-CSRF-Token": "test-csrf-value" }),
        body: '{"course_id":"cell-biology"}',
      }),
    );
    vi.unstubAllGlobals();
  });
  it("keeps malformed server error bodies out of learner-facing errors", async () => {
    vi.stubGlobal(
      "fetch",
      vi
        .fn()
        .mockResolvedValue(
          new Response("<html>unavailable</html>", { status: 503 }),
        ),
    );
    await expect(api.courses()).rejects.toBeInstanceOf(ApiError);
    await expect(api.courses()).rejects.toThrow("Request failed (503)");
    vi.unstubAllGlobals();
  });
  it("updates a selected enrollment version without using the new-course enroll route", async () => {
    const fetchMock = vi
      .fn()
      .mockResolvedValueOnce(
        new Response(
          JSON.stringify({
            user: { id: "guest", email: null, is_guest: true },
            csrf_token: "migration-csrf",
          }),
          { status: 200 },
        ),
      )
      .mockResolvedValueOnce(
        new Response(
          JSON.stringify({
            course_id: "cell-biology",
            content_version: "0.2.0",
            created_at: "2026-10-05",
          }),
          { status: 200 },
        ),
      );
    vi.stubGlobal("fetch", fetchMock);
    await api.session();
    await api.upgradeEnrollment("cell-biology");
    expect(fetchMock).toHaveBeenLastCalledWith(
      "/api/v1/enrollments/cell-biology/version",
      expect.objectContaining({
        method: "PUT",
        credentials: "include",
        headers: expect.objectContaining({ "X-CSRF-Token": "migration-csrf" }),
        body: "{}",
      }),
    );
    vi.unstubAllGlobals();
  });

  it("forwards AbortSignal options across GET helpers, benchReplay, and reviewCard", async () => {
    const fetchMock = vi.fn().mockImplementation(
      async () =>
        new Response(JSON.stringify({}), {
          status: 200,
          headers: { "Content-Type": "application/json" },
        }),
    );
    vi.stubGlobal("fetch", fetchMock);
    try {
      const controller = new AbortController();
      const options = { signal: controller.signal };

      await api.enrollments(options);
      await api.bookmarks(options);
      await api.gradedAssessment("genetics", "hw-1", options);
      await api.practiceAssessment("genetics", "practice-1", options);
      await api.caseDrafts("genetics", options);
      await api.courses(options);
      await api.benchReplay("pipette", 42, "guided", [], options);
      await api.reviewCard("genetics", "card-1", "good", options);

      expect(fetchMock).toHaveBeenCalledTimes(8);
      const expectedPaths = [
        ["/api/v1/enrollments", "GET"],
        ["/api/v1/bookmarks", "GET"],
        ["/api/v1/assessments/genetics/hw-1/questions", "GET"],
        ["/api/v1/assessments/genetics/practice-1/practice-questions", "GET"],
        ["/api/v1/case-drafts/genetics", "GET"],
        ["/api/v1/courses", "GET"],
        ["/api/v1/bench/protocols/pipette/replay", "POST"],
        ["/api/v1/courses/genetics/cards/card-1/reviews", "POST"],
      ];
      for (let i = 0; i < expectedPaths.length; i += 1) {
        const [url, method] = expectedPaths[i];
        expect(fetchMock).toHaveBeenNthCalledWith(
          i + 1,
          url,
          expect.objectContaining({
            method,
            signal: controller.signal,
          }),
        );
      }
    } finally {
      vi.unstubAllGlobals();
    }
  });

  it("detects AbortError instances and plain abort objects while rejecting other values", () => {
    expect(
      isAbortError(
        new DOMException("The operation was aborted.", "AbortError"),
      ),
    ).toBe(true);
    expect(isAbortError({ name: "AbortError" })).toBe(true);
    expect(isAbortError(new Error("Request failed"))).toBe(false);
    expect(isAbortError(new ApiError("Service unavailable", 503))).toBe(false);
    expect(isAbortError({ name: "TimeoutError" })).toBe(false);
    expect(isAbortError(null)).toBe(false);
    expect(isAbortError(undefined)).toBe(false);
    expect(isAbortError("AbortError")).toBe(false);
    expect(isAbortError(404)).toBe(false);
  });
});
