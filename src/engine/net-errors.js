// Traduce i guasti di rete e di caricamento in messaggi chiari, con cosa fare.

const NET_RE = /failed to fetch|networkerror|network error|load failed|err_internet|err_network|importing a module script failed|failed to fetch dynamically imported module|error loading dynamically imported module|could not be loaded|404|fetch|timed? ?out|non si è avviato in tempo/i;

export function isOffline() {
  return typeof navigator !== 'undefined' && navigator.onLine === false;
}

export function looksLikeNetworkError(err) {
  return NET_RE.test(String(err?.message || err || ''));
}

/** Messaggio per un linguaggio (runtime) che non si riesce a scaricare o avviare. */
export function runtimeLoadMessage(err, name = 'il linguaggio') {
  if (isOffline())
    return `Sei offline e ${name} non è ancora stato scaricato su questo dispositivo. Collegati a internet una volta: dopo il primo download funziona anche offline (puoi scaricarlo da Opzioni → Linguaggi).`;
  if (looksLikeNetworkError(err))
    return `Non riesco a scaricare ${name}: la connessione sembra instabile. Riprova tra poco; se succede ancora, ricarica la pagina.`;
  return `${name} non è riuscito a partire (${String(err?.message || err).slice(0, 140)}). Ricarica la pagina; se il problema resta, prova un altro browser.`;
}

/** Messaggio per una pagina (lezione, mappa…) che non si riesce a caricare. */
export function pageLoadMessage(err) {
  if (isOffline()) return 'Sei offline e questa pagina non è ancora stata salvata sul dispositivo. Torna online per aprirla la prima volta.';
  if (looksLikeNetworkError(err)) return 'Non riesco a caricare questa pagina: la connessione sembra instabile. Riprova tra poco.';
  return `Qualcosa è andato storto: ${String(err?.message || err).slice(0, 160)}`;
}
