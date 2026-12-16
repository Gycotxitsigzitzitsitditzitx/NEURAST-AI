# NEURAST AI — Android local-model app

This repository builds an Android APK using the official `llama.cpp` Android application as its inference foundation.

## What this first build contains

- Android app based on the official llama.cpp Android demo.
- On-device GGUF inference through llama.cpp.
- Model selection/import features provided by the upstream demo.
- NEURAST AI launcher name and Android application ID.
- GitHub Actions workflow for building a debug APK for Android ARM64 / supported Android devices.

The upstream Android sample currently declares `minSdk 33`; this means Android 13 or newer. The APK is built from upstream source at build time, not from a precompiled binary committed to this repository.

## Build the APK

1. Open the **Actions** tab in this repository.
2. Select **Build NEURAST AI APK**.
3. Press **Run workflow**.
4. Wait for the run to finish successfully.
5. Open the completed run and download the artifact named **NEURAST-AI-Android-APK**.
6. Extract the artifact ZIP and install the APK on your phone.

The first build may take several minutes because GitHub Actions downloads and compiles llama.cpp.

## Model file

The GGUF model is **not included** in the APK or repository. Import a compatible GGUF model inside the app. Keep in mind that model files can be large and inference speed depends on the phone's RAM, CPU and model quantization.

## Important status

This is an initial branded build of the upstream Android demo, not yet a fully custom NEURAST interface. The app's inference engine and core model-loading flow come from the upstream project. Custom chat design, Russian system-prompt presets, conversation history improvements and model-management polish can be added in later iterations.

## Upstream

- https://github.com/ggml-org/llama.cpp
- Android build guide: https://github.com/ggml-org/llama.cpp/blob/master/docs/android.md

The upstream project is distributed under its own license. Review and retain its license and notices when redistributing builds.
