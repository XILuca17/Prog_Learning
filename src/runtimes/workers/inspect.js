// Formattazione dei valori simile a quella di Node.js (console.log).
export function inspect(v, depth = 0, seen = new Set()) {
  if (v === null) return 'null';
  if (v === undefined) return 'undefined';
  const t = typeof v;
  if (t === 'string') return depth === 0 ? v : `'${v.replace(/'/g, "\\'")}'`;
  if (t === 'number') return Object.is(v, -0) ? '-0' : String(v);
  if (t === 'bigint') return `${v}n`;
  if (t === 'boolean') return String(v);
  if (t === 'symbol') return v.toString();
  if (t === 'function') return v.name ? `[Function: ${v.name}]` : '[Function (anonymous)]';
  if (seen.has(v)) return '[Circular *1]';
  if (depth > 3) return Array.isArray(v) ? '[Array]' : '[Object]';
  seen.add(v);
  try {
    if (v instanceof Error) return v.stack ? `${v.name}: ${v.message}` : String(v);
    if (v instanceof Date) return v.toISOString();
    if (v instanceof RegExp) return String(v);
    if (Array.isArray(v)) {
      if (!v.length) return '[]';
      const items = v.map((x) => inspect(x, depth + 1, seen));
      const one = `[ ${items.join(', ')} ]`;
      return one.length <= 72 ? one : `[\n${items.map((i) => '  '.repeat(depth + 1) + i).join(',\n')}\n${'  '.repeat(depth)}]`;
    }
    if (v instanceof Map) {
      const items = [...v].map(([k, x]) => `${inspect(k, depth + 1, seen)} => ${inspect(x, depth + 1, seen)}`);
      return `Map(${v.size}) {${items.length ? ' ' + items.join(', ') + ' ' : ''}}`;
    }
    if (v instanceof Set) {
      const items = [...v].map((x) => inspect(x, depth + 1, seen));
      return `Set(${v.size}) {${items.length ? ' ' + items.join(', ') + ' ' : ''}}`;
    }
    const keys = Object.keys(v);
    const ctor = v.constructor && v.constructor !== Object && v.constructor.name ? v.constructor.name + ' ' : '';
    if (!keys.length) return `${ctor}{}`;
    const items = keys.map((k) => `${/^[A-Za-z_$][\w$]*$/.test(k) ? k : `'${k}'`}: ${inspect(v[k], depth + 1, seen)}`);
    const one = `${ctor}{ ${items.join(', ')} }`;
    return one.length <= 72 ? one : `${ctor}{\n${items.map((i) => '  '.repeat(depth + 1) + i).join(',\n')}\n${'  '.repeat(depth)}}`;
  } finally {
    seen.delete(v);
  }
}
