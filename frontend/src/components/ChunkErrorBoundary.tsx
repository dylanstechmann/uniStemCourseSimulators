import { Component, Fragment, type ReactNode } from "react";

interface ChunkErrorBoundaryProps {
  resetKey?: string;
  label?: string;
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
  state: ChunkErrorBoundaryState = {
    hasError: false,
    retryCount: 0,
  };

  static getDerivedStateFromError(): Partial<ChunkErrorBoundaryState> {
    return { hasError: true };
  }

  componentDidCatch(error: Error) {
    console.warn("Unable to load view chunk", error.name || "Error");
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
      return (
        <section className="card error" role="alert">
          <h2>{heading}</h2>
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

    return (
      <Fragment key={this.state.retryCount}>{this.props.children}</Fragment>
    );
  }
}
