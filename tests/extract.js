// Pull a top-level `const NAME = <literal>` out of index.html's inline script and evaluate just
// that literal, so data can be tested without a browser or any dependencies.
const fs = require("node:fs");
const path = require("node:path");
const vm = require("node:vm");

const HTML = fs.readFileSync(path.join(__dirname, "..", "index.html"), "utf8");

function literalEnd(src, start) {
  const open = src[start];
  const pairs = { "[": "]", "{": "}", "(": ")" };
  if (!pairs[open]) {
    // scalar such as a string or number: read to the end of the statement
    const m = /^('(?:[^'\\]|\\.)*'|"(?:[^"\\]|\\.)*"|[^;\n]+)/.exec(src.slice(start));
    return start + m[0].length;
  }
  const stack = [];
  for (let i = start; i < src.length; i++) {
    const c = src[i];
    if (c === "'" || c === '"' || c === "`") {
      for (i++; i < src.length && src[i] !== c; i++) if (src[i] === "\\") i++;
      continue;
    }
    if (c === "/" && src[i + 1] === "/") { i = src.indexOf("\n", i); continue; }
    if (c === "/" && src[i + 1] === "*") { i = src.indexOf("*/", i) + 1; continue; }
    if (pairs[c]) stack.push(pairs[c]);
    else if (c === stack[stack.length - 1]) { stack.pop(); if (!stack.length) return i + 1; }
  }
  throw new Error("unbalanced literal");
}

function extract(name) {
  const re = new RegExp(`(?:const|let|var)\\s+${name}\\s*=\\s*`);
  const m = re.exec(HTML);
  if (!m) throw new Error(`${name} not found in index.html`);
  const start = m.index + m[0].length;
  const literal = HTML.slice(start, literalEnd(HTML, start));
  return vm.runInNewContext(`(${literal})`, {});
}

module.exports = { HTML, extract };

// Evaluate named top-level functions from the inline script against a sandbox (for example a fake `state`).
function extractFunctions(names, sandbox = {}) {
  let code = "";
  for (const name of names) {
    const m = new RegExp(`function\\s+${name}\\s*\\(`).exec(HTML);
    if (!m) throw new Error(`function ${name} not found in index.html`);
    const bodyStart = HTML.indexOf("{", m.index);
    code += HTML.slice(m.index, literalEnd(HTML, bodyStart)) + "\n";
  }
  const ctx = vm.createContext(sandbox);
  vm.runInContext(code, ctx);
  return ctx;
}

module.exports.extractFunctions = extractFunctions;
