import { useEffect } from "react";
import { render, screen } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { afterEach, describe, expect, it, vi } from "vitest";
import type { BenchRun } from "../types";
import PipetteBench3D, {
  nextCameraPosition,
  pipetteSceneState,
} from "./PipetteBench3D";

const graphics = vi.hoisted(() => ({
  fail: false,
  useFallback: false,
  frameloop: "",
  contactShadowMounts: 0,
  contactShadowFrames: [] as number[],
  orbitEnablePan: [] as boolean[],
  invalidate: vi.fn(),
  cameraPositionSet: vi.fn(),
  lookAt: vi.fn(),
}));

vi.mock("@react-three/fiber", () => ({
  Canvas: ({
    frameloop,
    fallback,
    children,
  }: {
    frameloop: string;
    fallback?: React.ReactNode;
    children: React.ReactNode;
  }) => {
    if (graphics.fail) throw new Error("WebGL unavailable");
    if (graphics.useFallback) return <>{fallback}</>;
    graphics.frameloop = frameloop;
    return <div>{children}</div>;
  },
  useThree: (selector: (state: unknown) => unknown) => {
    const state = {
      camera: {
        position: {
          x: 6.5,
          y: 5.2,
          z: 8.5,
          set: graphics.cameraPositionSet,
        },
        lookAt: graphics.lookAt,
      },
      invalidate: graphics.invalidate,
    };
    return selector(state);
  },
}));

vi.mock("@react-three/drei", () => ({
  ContactShadows: ({ frames }: { frames: number }) => {
    useEffect(() => {
      graphics.contactShadowMounts += 1;
    }, []);
    graphics.contactShadowFrames.push(frames);
    return null;
  },
  Html: ({ children }: { children: React.ReactNode }) => <div>{children}</div>,
  OrbitControls: ({ enablePan }: { enablePan: boolean }) => {
    graphics.orbitEnablePan.push(enablePan);
    return null;
  },
}));

afterEach(() => {
  graphics.fail = false;
  graphics.useFallback = false;
  graphics.frameloop = "";
  graphics.contactShadowMounts = 0;
  graphics.contactShadowFrames.length = 0;
  graphics.orbitEnablePan.length = 0;
  graphics.invalidate.mockClear();
  graphics.cameraPositionSet.mockClear();
  graphics.lookAt.mockClear();
  vi.restoreAllMocks();
});

function run(panels: BenchRun["panels"]): BenchRun {
  return {
    protocol_id: "micropipette-gravimetric-verification",
    protocol_version: "0.1.0",
    seed: 1,
    mode: "guided",
    finished: false,
    clock_minutes: 0,
    panels,
    log: [],
    guidance: null,
    debrief: null,
  };
}

const samplePanels: BenchRun["panels"] = [
  {
    title: "Pipette",
    rows: [
      ["Volume setting", "1000 µL"],
      ["Tip", "fitted, pre-wetted"],
      ["In tip", "water (about 1000 µL)"],
    ],
  },
  {
    title: "Bench",
    rows: [
      ["Balance", "998.7 mg displayed (readability 0.1 mg)"],
      ["Water temperature", "21.4 °C"],
      ["Readings recorded", "3"],
    ],
  },
];

describe("pipette 3D scene state", () => {
  it("uses only visible server panels and preserves their readings", () => {
    const state = pipetteSceneState(run(samplePanels));
    expect(state).toMatchObject({
      volume: "1000 µL",
      hasTip: true,
      prewetted: true,
      hasLiquid: true,
      balance: "998.7 mg",
      temperature: "21.4 °C",
      readings: "3",
    });
    expect(state.description).toContain("998.7 mg displayed");
  });

  it("distinguishes an empty, tipless pipette from a dry fitted tip", () => {
    const empty = pipetteSceneState(
      run([
        {
          title: "Pipette",
          rows: [
            ["Volume setting", "500 µL"],
            ["Tip", "none"],
            ["In tip", "nothing"],
          ],
        },
        { title: "Bench", rows: [["Balance", "0.0 mg displayed"]] },
      ]),
    );
    expect(empty.hasTip).toBe(false);
    expect(empty.prewetted).toBe(false);
    expect(empty.hasLiquid).toBe(false);
    expect(empty.balance).toBe("0.0 mg");
    expect(empty.temperature).toBe("");
  });
});

describe("pipette 3D camera commands", () => {
  it("rotates, clamps zoom between MIN and MAX, handles zero-distance fallback, and resets", () => {
    const initial: [number, number, number] = [6.5, 5.2, 8.5];
    const distance = (position: [number, number, number]) =>
      Math.hypot(position[0], position[1] - 0.65, position[2]);

    const rotated = nextCameraPosition("rotate-left", initial);
    expect(rotated).not.toEqual(initial);
    expect(distance(rotated)).toBeCloseTo(distance(initial));
    const restored = nextCameraPosition("rotate-right", rotated);
    restored.forEach((coordinate, index) =>
      expect(coordinate).toBeCloseTo(initial[index]),
    );

    expect(distance(nextCameraPosition("zoom-in", initial))).toBeLessThan(
      distance(initial),
    );
    expect(distance(nextCameraPosition("zoom-out", initial))).toBeGreaterThan(
      distance(initial),
    );
    expect(
      distance(nextCameraPosition("zoom-in", [0.01, 0.66, 0.01])),
    ).toBeCloseTo(5);
    expect(distance(nextCameraPosition("zoom-out", [16, 12, 22]))).toBeCloseTo(
      14,
    );

    // Zero-distance from CAMERA_TARGET falls back cleanly to default camera position
    expect(nextCameraPosition("zoom-in", [0, 0.65, 0])).toEqual(initial);
    expect(nextCameraPosition("zoom-out", [0, 0.65, 0])).toEqual(initial);

    expect(nextCameraPosition("reset", rotated)).toEqual(initial);
  });
});

describe("pipette 3D scene accessibility, performance, and fallback", () => {
  it("renders keyboard view controls, demand frameloop invalidation, single-mount ContactShadows, and aria-describedby text", async () => {
    const user = userEvent.setup();
    vi.spyOn(console, "error").mockImplementation(() => {});
    const { rerender } = render(<PipetteBench3D run={run(samplePanels)} />);

    expect(
      screen.getByRole("heading", { name: "Interactive 3D bench" }),
    ).toBeInTheDocument();
    expect(screen.getByText("Visual model · not to scale")).toBeInTheDocument();

    const canvasRegion = screen.getByRole("region", {
      name: "Interactive 3D micropipette bench illustration",
    });
    expect(canvasRegion).toHaveAttribute(
      "aria-describedby",
      "pipette-3d-description",
    );
    expect(graphics.frameloop).toBe("demand");
    expect(graphics.orbitEnablePan).toEqual([false]);
    expect(graphics.contactShadowMounts).toBe(1);
    expect(graphics.contactShadowFrames).toEqual([1]);

    // Updating pipette state invalidates on demand without remounting ContactShadows
    const updatedPanels = structuredClone(samplePanels);
    updatedPanels[1].rows[0][1] = "1001.2 mg displayed (readability 0.1 mg)";
    const invalidationsBeforeUpdate = graphics.invalidate.mock.calls.length;
    rerender(<PipetteBench3D run={run(updatedPanels)} />);
    expect(graphics.contactShadowMounts).toBe(1);
    expect(graphics.invalidate.mock.calls.length).toBeGreaterThan(
      invalidationsBeforeUpdate,
    );

    const invalidationsBeforeClick = graphics.invalidate.mock.calls.length;
    await user.click(screen.getByRole("button", { name: "Rotate left" }));
    expect(graphics.invalidate.mock.calls.length).toBeGreaterThan(
      invalidationsBeforeClick,
    );
    expect(graphics.cameraPositionSet).toHaveBeenCalled();
    expect(graphics.lookAt).toHaveBeenCalledWith(0, 0.65, 0);

    await user.click(screen.getByRole("button", { name: "Rotate right" }));
    await user.click(screen.getByRole("button", { name: "Zoom in" }));
    await user.click(screen.getByRole("button", { name: "Zoom out" }));
    await user.click(screen.getByRole("button", { name: "Reset 3D view" }));

    await user.click(screen.getByText("3D scene text description"));
    const description = document.getElementById("pipette-3d-description");
    expect(description).toBeVisible();
    expect(description).toHaveTextContent("1001.2 mg displayed");
  });

  it("hides 3D view controls and retains #pipette-3d-description when GraphicsBoundary catches a WebGL error", () => {
    vi.spyOn(console, "error").mockImplementation(() => {});
    graphics.fail = true;
    render(<PipetteBench3D run={run(samplePanels)} />);

    expect(screen.getByRole("status")).toHaveTextContent(
      "3D graphics are unavailable",
    );
    expect(
      screen.queryByRole("group", { name: "3D view controls" }),
    ).toBeNull();
    const description = document.getElementById("pipette-3d-description");
    expect(description).not.toBeNull();
    expect(description).toHaveTextContent("998.7 mg displayed");
  });

  it("hides 3D view controls and retains #pipette-3d-description when Canvas renders WebGL fallback", () => {
    graphics.useFallback = true;
    render(<PipetteBench3D run={run(samplePanels)} />);

    expect(screen.getByRole("status")).toHaveTextContent(
      "3D graphics are unavailable",
    );
    expect(
      screen.queryByRole("group", { name: "3D view controls" }),
    ).toBeNull();
    const description = document.getElementById("pipette-3d-description");
    expect(description).not.toBeNull();
    expect(description).toHaveTextContent("998.7 mg displayed");
  });
});
