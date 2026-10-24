const path = require('path');

// webpack runs from the product root and a feature cannot add to the
// product's node_modules, so uvl-parser and its antlr4 (the versions uvlhub's
// lockfile pinned) ship in assets/vendor/npm, each with its licence, and are
// resolved from there first.
module.exports = {
  entry: path.resolve(__dirname, './scripts.js'),
  output: {
    filename: 'uvl.bundle.js',
    path: path.resolve(__dirname, '../dist'),
  },
  resolve: {
    modules: [path.resolve(__dirname, '../vendor/npm'), 'node_modules'],
    fallback: {
      fs: false,
    },
  },
  mode: 'development',
};
