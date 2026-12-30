---
title: Benchmarks
description: Measure how fast your computer answers with different AI models and choose whether to send the results to Autobahn.
---

A benchmark measures how fast an AI model answers on your computer. You can compare installed models or see how speed changes when several requests arrive at once.

## Run a benchmark

1. In **Devices**, open **Benchmark** for your computer.
2. Under **Models**, select the installed models you want to compare.
3. Select **Quick** for one request at a time, or **Start** for the full benchmark. Both buttons start the measurement immediately.

Autobahn loads each model and shows progress as it measures speed. If a benchmark is already running, the next one waits.

![An example with one model selected and the Quick and Start buttons above the list.](/docs/illustrations/benchmarks-light.png)

The speed shown beside the selected model is an example.

## Results

The chart shows tokens per second. A token is a short piece of text. A higher number means the model writes faster. To judge accuracy, check the answers themselves.

Compare results for the same input length and number of requests. A row marked “×2” gives the combined speed of two requests running together.

## Sharing

Quick results stay on your computer. You can contribute a full result to help the Autobahn team compare models on similar computers.

The result includes speed, hardware, system details, model, engine, settings and app version. It excludes chats, personal names and the contents of your files.

Opening **Share** to preview the picture sends nothing. Autobahn tries to send the result to the team when you select **Send** or copy, save or share the picture.

You can still copy or save the picture offline. Sharing can succeed even if delivery to the team fails. Look for **Received** to confirm delivery.

![Quick results stay local. For a full result, Autobahn tries to send it when you choose Send or use a sharing option. Received confirms delivery.](/docs/illustrations/benchmark-sharing-light.png)
