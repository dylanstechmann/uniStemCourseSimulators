import {
  createContext,
  createElement,
  lazy,
  useContext,
  type ComponentProps,
  type ComponentType,
  type LazyExoticComponent,
} from "react";

export const ChunkRetryContext = createContext<string>("default");

// eslint-disable-next-line @typescript-eslint/no-explicit-any
export function retryableLazy<T extends ComponentType<any>>(
  factory: () => Promise<{ default: T }>,
): ComponentType<ComponentProps<T>> {
  let current: LazyExoticComponent<T> | null = null;
  let failed = false;
  let failedToken: string | null = null;

  function createLazy(token: string): LazyExoticComponent<T> {
    const instance: LazyExoticComponent<T> = lazy(() => {
      const markFailed = () => {
        if (current === instance) {
          failed = true;
          failedToken = token;
        }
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
    const token = useContext(ChunkRetryContext);
    if (!current || (failed && token !== failedToken)) {
      failed = false;
      failedToken = null;
      current = createLazy(token);
    }
    return createElement(current, props);
  };
}
