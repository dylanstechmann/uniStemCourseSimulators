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
  let resolved = false;
  const observedTokens = new Set<string>();

  function createLazy(): LazyExoticComponent<T> {
    const instance: LazyExoticComponent<T> = lazy(() => {
      const markFailed = () => {
        if (current === instance) {
          failed = true;
        }
      };
      try {
        return factory().then(
          (module) => {
            if (current === instance) {
              resolved = true;
              observedTokens.clear();
            }
            return module;
          },
          (error: unknown) => {
            markFailed();
            throw error;
          },
        );
      } catch (error) {
        markFailed();
        return Promise.reject(error);
      }
    });
    return instance;
  }

  return function RetryableLazyComponent(props: ComponentProps<T>) {
    const token = useContext(ChunkRetryContext);
    if (!current || (failed && !observedTokens.has(token))) {
      failed = false;
      resolved = false;
      observedTokens.clear();
      observedTokens.add(token);
      current = createLazy();
    } else if (!resolved) {
      observedTokens.add(token);
    }
    return createElement(current, props);
  };
}
