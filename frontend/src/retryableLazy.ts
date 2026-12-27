import {
  createElement,
  lazy,
  type ComponentProps,
  type ComponentType,
  type LazyExoticComponent,
} from "react";

const failedResetters = new Set<() => void>();

export function resetFailedLazyImports(): void {
  for (const reset of failedResetters) {
    reset();
  }
  failedResetters.clear();
}

// eslint-disable-next-line @typescript-eslint/no-explicit-any
export function retryableLazy<T extends ComponentType<any>>(
  factory: () => Promise<{ default: T }>,
): ComponentType<ComponentProps<T>> {
  let current: LazyExoticComponent<T> | null = null;

  function createLazy(): LazyExoticComponent<T> {
    const instance: LazyExoticComponent<T> = lazy(() => {
      const markFailed = () => {
        failedResetters.add(() => {
          if (current === instance) {
            current = null;
          }
        });
      };
      try {
        return factory().catch((error: unknown) => {
          markFailed();
          throw error;
        });
      } catch (error) {
        markFailed();
        return Promise.reject(error);
      }
    });
    return instance;
  }

  return function RetryableLazyComponent(props: ComponentProps<T>) {
    if (!current) {
      current = createLazy();
    }
    return createElement(current, props);
  };
}
