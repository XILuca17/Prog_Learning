// Da importare nei worker di esecuzione.
/** Da chiamare dentro i worker, DOPO aver caricato il runtime: toglie rete e storage. */
export function lockDownWorkerGlobals(scope = self) {
  const kill = [
    'fetch', 'XMLHttpRequest', 'WebSocket', 'EventSource', 'importScripts', 'indexedDB',
    'caches', 'BroadcastChannel', 'Worker', 'SharedWorker', 'WebTransport', 'RTCPeerConnection',
  ];
  for (const k of kill) {
    try {
      Object.defineProperty(scope, k, { value: undefined, configurable: false, writable: false });
    } catch {
      try { scope[k] = undefined; } catch { /* ignora */ }
    }
  }
  try {
    if (scope.navigator) Object.defineProperty(scope.navigator, 'storage', { value: undefined });
  } catch { /* ignora */ }
}
