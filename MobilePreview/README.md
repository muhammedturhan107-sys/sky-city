# İstanbul City Mobile Preview

This is a separate Android preview shell for the Istanbul landmark assets, not an Unreal Engine APK or the complete open-world game.

## Build

The GitHub Actions workflow `.github/workflows/android-preview.yml` downloads the three CC0 GLB models, validates the downloads, and runs Gradle to create a debug APK.

Open the repository's **Actions** tab and select **Android Mobile Preview APK**. The APK is published as the workflow artifact `istanbul-city-mobile-debug-apk`.

The preview uses Android WebView plus Google's model-viewer component. Internet access is required to load the viewer library; the three GLB files are packaged into the APK by CI.
