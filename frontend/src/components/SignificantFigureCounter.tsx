export function SignificantFigureCounter({ count }: { count: number }) {
  return (
    <span className="muted sigfig-counter">
      {" "}
      · {count} significant {count === 1 ? "figure" : "figures"} detected
    </span>
  );
}
