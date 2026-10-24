import { FeatureModel } from "uvl-parser";

// The check of a UVL model in the browser, on dataset's upload form: hubfile's
// upload zone reads each file of a type that has a check
// (window.SPLENT.hubfile.fileChecks, by the type's name) as it is dropped,
// and shows what the check throws, before the server checks the file again.
// This bundle loads after hubfile's (dataset.form.scripts), and the zone asks
// for the checks only when a file comes, so the order does not matter.
const splent = (window.SPLENT = window.SPLENT || {});
const hubfile = (splent.hubfile = splent.hubfile || {});
hubfile.fileChecks = hubfile.fileChecks || {};

hubfile.fileChecks.uvl = (text) => {
    try {
        new FeatureModel(text).getFeatureModel();
    } catch (error) {
        throw new Error(`Syntax error: ${error.message}`);
    }
};
