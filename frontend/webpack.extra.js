// What the SPLENT preset does not set for this feature. uvl-parser's antlr4
// imports Node's fs for its FileStream, which the check in the browser never
// uses, so the bundle resolves fs to nothing instead of failing to build.
module.exports = {
  resolve: { fallback: { fs: false } },
};
