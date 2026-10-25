// The fs uvl-parser's FeatureModel imports, for the browser: it asks fs
// whether its argument is a file before it parses text, and in a browser
// nothing is. Without fs the call throws and uvl-parser logs the error on
// every model it checks, which uvlhub's build kept out of the console too.
export default {
    statSync() {
        return false;
    },
};
