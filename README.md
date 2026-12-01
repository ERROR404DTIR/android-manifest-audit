# Android Manifest Audit

Inspect Android app manifest settings before packaging a release.

<p align="center"><img src="assets/banner.svg" alt="Android Manifest Audit animated banner" width="100%"></p>

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB) ![Runtime](https://img.shields.io/badge/Runtime-stdlib-16A34A) ![License](https://img.shields.io/badge/License-MIT-8B5CF6)

## Why it exists

A manifest can accidentally expose components, enable cleartext traffic or ship with debugging enabled. This local report makes those declarations visible before release.

## Features

- Lists declared permissions and SDK levels.
- Flags debuggable and cleartext application settings.
- Finds explicitly exported components without a component permission.
- Reads XML only; no APK is executed.

## Run

```bash
python3 main.py AndroidManifest.xml
python3 main.py AndroidManifest.xml --json
python3 -m unittest discover -s tests -v
```

## Limitations

This is a static manifest review, not a complete Android security assessment. Merged manifests, runtime behavior, network security config and platform-version defaults need separate review.

## License

MIT. See [LICENSE](LICENSE).

More tools: [error404dt.ir](https://error404dt.ir).
