import {
  adaptiveThemeStroke,
  themeFill,
  themeInk,
  type BadgeState,
} from "./shared";

export type ThresholdBarProps = {
  x: number;
  y: number;
  width: number;
  height?: number;
  label: string;
  readout: string;
  readoutFill: string;
  fillWidth: number | null;
  fillColor: string;
  thresholdX?: number;
  thresholdHalved?: boolean;
};

export function ThresholdBar({
  x,
  y,
  width,
  height = 12,
  label,
  readout,
  readoutFill,
  fillWidth,
  fillColor,
  thresholdX,
  thresholdHalved = false,
}: ThresholdBarProps) {
  const rightX = x + width;
  const barY = y + 5;
  const topY = barY - (thresholdHalved ? 2 : 3);
  const botY = barY + height + (thresholdHalved ? 2 : 3);
  return (
    <>
      <text
        x={x}
        y={y}
        fontSize="8.5"
        fontWeight="600"
        fill="var(--graph-text)"
      >
        {label}
      </text>
      <text
        x={rightX}
        y={y}
        textAnchor="end"
        fontSize="8.5"
        fontWeight="700"
        fill={readoutFill}
      >
        {readout}
      </text>
      <rect
        x={x}
        y={barY}
        width={width}
        height={height}
        rx="3"
        fill="var(--paper)"
        stroke="var(--graph-border)"
        strokeWidth="1"
      />
      {fillWidth !== null && (
        <rect
          x={x}
          y={barY + 1}
          width={Math.max(3, fillWidth).toFixed(1)}
          height={height - 2}
          rx="2"
          fill={fillColor}
        />
      )}
      {thresholdX !== undefined && (
        <>
          <line
            x1={thresholdX.toFixed(1)}
            y1={topY}
            x2={thresholdX.toFixed(1)}
            y2={botY}
            stroke="var(--paper)"
            strokeWidth="3.2"
          />
          <line
            x1={thresholdX.toFixed(1)}
            y1={topY}
            x2={thresholdX.toFixed(1)}
            y2={botY}
            stroke="var(--warn-ink)"
            strokeWidth="1.6"
            strokeDasharray="2 2"
          />
        </>
      )}
    </>
  );
}

export type FlowsheetStageProps = {
  x: number;
  width: number;
  title: string;
  metricText: string;
  stageState: BadgeState;
  pillState: BadgeState;
  pillText: string;
};

export function FlowsheetStage({
  x,
  width,
  title,
  metricText,
  stageState,
  pillState,
  pillText,
}: FlowsheetStageProps) {
  const cx = x + width / 2;
  const pillFill =
    pillState === "neutral" ? "var(--paper)" : themeFill(pillState);
  const pillStroke =
    pillState === "neutral"
      ? "var(--graph-border)"
      : adaptiveThemeStroke(pillState);
  return (
    <>
      <rect
        x={x}
        y="34"
        width={width}
        height="68"
        rx="5"
        fill={themeFill(stageState)}
        stroke={adaptiveThemeStroke(stageState)}
        strokeWidth="1.5"
      />
      <text
        x={cx}
        y="49"
        textAnchor="middle"
        fontSize="9.5"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        {title}
      </text>
      <text
        x={cx}
        y="65"
        textAnchor="middle"
        fontSize="8.5"
        fontWeight="600"
        fill={themeInk(stageState)}
      >
        {metricText}
      </text>
      <rect
        x={x + 10}
        y="74"
        width={width - 20}
        height="20"
        rx="3"
        fill={pillFill}
        stroke={pillStroke}
        strokeWidth="1.2"
      />
      <text
        x={cx}
        y="87"
        textAnchor="middle"
        fontSize="8"
        fontWeight="700"
        fill={themeInk(pillState)}
      >
        {pillText}
      </text>
    </>
  );
}
