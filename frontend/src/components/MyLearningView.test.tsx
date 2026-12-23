import { render, screen, within } from "@testing-library/react";
import { describe, expect, it } from "vitest";
import type { CourseSummary, Enrollment } from "../types";
import { MyLearningView } from "./MyLearningView";

const courses: CourseSummary[] = [
  {
    id: "cell-biology",
    title: "Foundations of Cell and Molecular Biology",
    description: "Reason about cells and molecular experiments.",
    domain: "Life sciences",
    level: "Year 1",
    maturity: "partial",
    version: "0.4.0",
    lesson_count: 14,
    limitations: ["Partial package."],
  },
  {
    id: "biophysics",
    title: "Biophysics",
    description: "Quantitative mechanics and transport in living systems.",
    domain: "Life sciences",
    level: "Year 3",
    maturity: "partial",
    version: "0.2.0",
    lesson_count: 12,
    limitations: ["Partial package."],
  },
  {
    id: "circuits",
    title: "Circuits I",
    description: "Analyze linear electrical networks.",
    domain: "Engineering",
    level: "Year 2",
    maturity: "partial",
    version: "0.3.0",
    lesson_count: 10,
    limitations: ["Partial package."],
  },
];

describe("MyLearningView personal study dashboard", () => {
  it("renders summary metrics, version-update alert, enrolled quick-actions, and bookmarked-for-later section", () => {
    const enrollments: Enrollment[] = [
      {
        course_id: "cell-biology",
        content_version: "0.3.0",
        created_at: "2026-01-01T00:00:00Z",
      },
      {
        course_id: "biophysics",
        content_version: "0.2.0",
        created_at: "2026-01-02T00:00:00Z",
      },
    ];
    render(
      <MyLearningView
        courses={courses}
        enrollments={enrollments}
        bookmarks={["cell-biology", "circuits"]}
        hasSession
        needsVersionReview
      />,
    );

    expect(
      screen.getByRole("heading", { name: "My learning", level: 1 }),
    ).toBeInTheDocument();

    const summary = screen.getByLabelText("Learning summary");
    expect(
      within(summary).getByText("Enrolled courses").nextElementSibling,
    ).toHaveTextContent("2");
    expect(
      within(summary).getByText("Bookmarked courses").nextElementSibling,
    ).toHaveTextContent("2");

    expect(screen.getByRole("status")).toHaveTextContent(
      /Version update review needed.*1 enrolled course has a newer content version/,
    );

    const enrolledSection = screen
      .getByRole("heading", { name: "Enrolled courses", level: 2 })
      .closest("section")!;
    const cellCard = within(enrolledSection)
      .getByRole("link", {
        name: "Foundations of Cell and Molecular Biology",
      })
      .closest("article")!;
    expect(within(cellCard).getByText("v0.3.0")).toBeInTheDocument();
    expect(
      within(cellCard).getByText("Update available (v0.4.0)"),
    ).toBeInTheDocument();
    expect(within(cellCard).getByText("Bookmarked")).toBeInTheDocument();
    expect(
      within(cellCard).getByRole("link", { name: "Open course" }),
    ).toHaveAttribute("href", "#/course/cell-biology");
    expect(
      within(cellCard).getByRole("link", { name: "Practice gradebook" }),
    ).toHaveAttribute("href", "#/course/cell-biology/gradebook");
    expect(
      within(cellCard).getByRole("link", { name: "Review queue" }),
    ).toHaveAttribute("href", "#/course/cell-biology/review");
    expect(
      within(cellCard).getByRole("link", { name: "Case studio" }),
    ).toHaveAttribute("href", "#/course/cell-biology/cases");

    // Bookmarked for later lists only unenrolled bookmarked courses (circuits, not cell-biology).
    const bookmarkedSection = screen
      .getByRole("heading", { name: "Bookmarked for later", level: 2 })
      .closest("section")!;
    expect(
      within(bookmarkedSection).getByRole("link", { name: "Circuits I" }),
    ).toHaveAttribute("href", "#/course/circuits");
    expect(
      within(bookmarkedSection).getByRole("link", {
        name: "Open course to enroll",
      }),
    ).toHaveAttribute("href", "#/course/circuits");
    expect(
      within(bookmarkedSection).queryByRole("link", {
        name: "Foundations of Cell and Molecular Biology",
      }),
    ).not.toBeInTheDocument();
  });

  it("shows guest/sign-in notice when unauthenticated and quiet hint when signed in without bookmarks", () => {
    const { rerender } = render(
      <MyLearningView
        courses={courses}
        enrollments={[]}
        bookmarks={[]}
        hasSession={false}
        needsVersionReview={false}
      />,
    );

    expect(
      screen.getByRole("link", { name: "Start a guest session or sign in" }),
    ).toHaveAttribute("href", "#/account");
    expect(screen.getByText(/No enrollments yet\./)).toBeInTheDocument();
    expect(
      screen.queryByRole("heading", { name: "Bookmarked for later" }),
    ).not.toBeInTheDocument();
    expect(screen.queryByRole("status")).not.toBeInTheDocument();

    rerender(
      <MyLearningView
        courses={courses}
        enrollments={[]}
        bookmarks={[]}
        hasSession
        needsVersionReview={false}
      />,
    );
    expect(screen.getByText(/Bookmark courses from the/)).toBeInTheDocument();
  });
});
