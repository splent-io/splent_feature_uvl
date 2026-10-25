// What the SPLENT preset does not set for this feature. uvl-parser's
// FeatureModel and its antlr4 import Node's fs, which the check in the
// browser never reads a file with: fs is a module of the feature's that
// says nothing is a file (assets/js/no-fs.js), so the bundle builds and the
// check logs nothing.
const path = require("node:path");

module.exports = {
  resolve: {
    fallback: {
      fs: path.resolve(__dirname, "../src/splent_io/splent_feature_uvl/assets/js/no-fs.js"),
    },
  },
};
