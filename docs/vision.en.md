# Carbon-S · Local vision setup

[简体中文](vision.md) · [Home](../README.md)

Run `python3 run.py` in the project root. Open the [local console](http://127.0.0.1:8765/). GitHub's file viewer cannot start the server.

1. Check the address is on 127.0.0.1. The preview opens in English. Select **简体中文** to switch languages and **English** to switch back.
2. Select **Enable camera** and allow video. The console shows the local instance and input resolution. Video stays on the device, with no audio, recording or uploads.
3. Select **Stop preview** or switch tabs to end the stream. Press Ctrl+C in the terminal to stop the server.

Close any app using the camera, or select **Camera-free mode**. If the port is busy, run `python3 run.py 8766` and use the printed URL.
