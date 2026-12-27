import { Component, Fragment, type ReactNode } from "react";
import { ChunkRetryContext } from "../retryableLazy";

let nextBoundaryInstanceId = 1;

interface ChunkErrorBoundaryProps {
  resetKey?: string;
  label?: string;
  headingLevel?: 1 | 2;
  onReload?: () => void;
  children: ReactNode;
}

interface ChunkErrorBoundaryState {
  hasError: boolean;
  retryCount: number;
}

export class ChunkErrorBoundary extends Component<
  ChunkErrorBoundaryProps,
  ChunkErrorBoundaryState
> {
  private readonly instanceId = nextBoundaryInstanceId++;

  state: ChunkErrorBoundaryState = {
    hasError: false,
    retryCount: 0,
  };

  static getDerivedStateFromError(): Partial<ChunkErrorBoundaryState> {
    return { hasError: true };
  }

  componentDidCatch(error: unknown) {
    const view = this.props.label ?? "view";
    const errorName =
      error instanceof Error ? error.name || "Error" : "UnknownError";
    console.warn(`Unable to load view chunk "${view}"`, errorName);
  }

  componentDidUpdate(prevProps: ChunkErrorBoundaryProps) {
    if (this.state.hasError && prevProps.resetKey !== this.props.resetKey) {
      this.setState({ hasError: false });
    }
  }

  private handleRetry = () => {
    this.setState((previous) => ({
      hasError: false,
      retryCount: previous.retryCount + 1,
    }));
  };

  private handleReload = () => {
    if (this.props.onReload) {
      this.props.onReload();
    } else {
      window.location.reload();
    }
  };

  render() {
    if (this.state.hasError) {
      const heading = this.props.label
        ? `Unable to load ${this.props.label}`
        : "Unable to load this view";
      const Heading = this.props.headingLevel === 1 ? "h1" : "h2";
      return (
        <section className="card error" role="alert">
          <Heading>{heading}</Heading>
          <p>
            This view could not be loaded. Check your connection, try again, or
            reload the page to fetch the latest version.
          </p>
          <div className="actions">
            <button type="button" onClick={this.handleRetry}>
              Retry
            </button>
            <button
              type="button"
              className="primary"
              onClick={this.handleReload}
            >
              Reload page
            </button>
          </div>
        </section>
      );
    }

    const token = `${this.instanceId}:${this.props.resetKey ?? ""}:${this.state.retryCount}`;
    return (
      <ChunkRetryContext.Provider value={token}>
        <Fragment key={this.state.retryCount}>{this.props.children}</Fragment>
      </ChunkRetryContext.Provider>
    );
  }
}
