// Entry point for splent_feature_uvl frontend assets.
// Add your JavaScript here. Webpack compiles this into assets/dist/splent_feature_uvl.bundle.js
//
// To load the compiled bundle in the product layout, register it in hooks.py:
//
//   from splent_framework.hooks.template_hooks import register_template_hook
//   from flask import url_for
//
//   def uvl_scripts():
//       return '<script src="' + url_for("uvl.assets", subfolder="dist", filename="splent_feature_uvl.bundle.js") + '"></script>'
//
//   register_template_hook("layout.scripts", uvl_scripts)
