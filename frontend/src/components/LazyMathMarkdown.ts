import { retryableLazy } from "../retryableLazy";

export const LazyMathMarkdown = retryableLazy(() => import("./MathMarkdown"));
