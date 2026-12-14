<h2 align="center">Hi, I’m <a href="https://tyui99.github.io/">Jiachi Zhang</a> 👋</h2>
<p align="center"><img src="assets/focus.svg" width="680" alt="Human–AI interaction · Multimodal learning · Efficient AI systems"></p>
<p align="center"><a href="https://tyui99.github.io/">Homepage</a> · <a href="https://scholar.google.com/citations?user=4BDSTP8AAAAJ">Scholar</a> · <a href="https://tyui99.github.io/files/Jiachi_ZHANG_CV.pdf">CV</a> · <a href="mailto:jingzhizhang569@gmail.com">Email</a> · <a href="README.zh-CN.md">中文</a></p>

My friends call me **Jacky**. I study Information Engineering at **South China University of Technology**.

- 🎙️ A useful reminder during rehearsal can ruin a take. **How can AI tell when to speak up?**
- 🛠️ I work on that question across the stack, from voice interfaces on glasses to inference on new hardware.
- 🎵 I used to lead a student art troupe. I sing along to Khalil Fong and play basketball and table tennis.

#### Projects

<table>
<tr>
<td width="49%"><a href="https://github.com/tyui99/SceneSync"><img src="assets/scenesync.webp" width="400" alt="SceneSync"></a></td>
<td><b><a href="https://github.com/tyui99/SceneSync">SceneSync</a></b><br>Rokid glasses relay cues and send photos back to the director.<br><a href="https://tyui99.github.io/SceneSync/">Live demo</a> · <a href="https://www.bilibili.com/video/BV12NCyzfEof/">43s video</a></td>
</tr>
<tr>
<td width="49%"><a href="https://github.com/tyui99/k100-omni-asr"><img src="assets/hygon.svg" width="400" alt="Omni ASR"></a></td>
<td><b><a href="https://github.com/tyui99/k100-omni-asr">Omni ASR</a></b><br>Qwen3-ASR on a Hygon DCU with a prefix cache comparison.<br><a href="https://github.com/tyui99/k100-omni-asr/blob/main/docs/reproduction.md">Setup</a> · <a href="https://github.com/tyui99/k100-omni-asr/blob/main/results/README.md">Measurements</a></td>
</tr>
</table>

<details>
<summary>See both sides of a prop reset</summary>

![Simulated director and glasses views, from dispatch to approval](https://raw.githubusercontent.com/tyui99/SceneSync/main/docs/readme/flow-en.webp)

The assistant uses task history to distinguish a missing photo from one waiting for approval. The director makes the final call. [Explore the implementation](https://github.com/tyui99/SceneSync#how-it-works)

</details>

<details>
<summary>Inspect the measurements and limits</summary>

Each configuration used one warm-up and ten sequential requests for the same 4.62-second clip on one K500SM_AI.

| Prefix cache | New input tokens per request | Median latency |
| --- | ---: | ---: |
| On | 1 | 559.5 ms |
| Off | 78 | 551.2 ms |

One clip and a fixed run order cannot establish a general speedup. [Raw timings](https://github.com/tyui99/k100-omni-asr/blob/main/results/nocache.json)

</details>

#### Research

Both of my first-author papers explore how a few hundred parameters can refine medical image segmentation.

<p align="center"><a href="https://tyui99.github.io/#research"><img width="510" src="assets/research.svg" alt="Mask refinement · schematic animation"></a></p>

**RIGS-Refiner** · APSIPA ASC 2026 · **Oral**<br>
A 519-parameter module identifies which regions of a polyp segmentation mask need correction. [Paper ↗](https://arxiv.org/abs/2607.03058) · [Code ↗](https://github.com/tyui99/RIGS-Refiner) · [Figure ↗](https://tyui99.github.io/images/research/rigs-refiner.jpg)

**Gain-Aware Controller** · ICONIP 2026<br>
A 189-parameter controller uses prediction uncertainty to refine segmentation across seven backbone models. [Paper ↗](https://arxiv.org/abs/2607.03062) · [Code ↗](https://github.com/tyui99/Gain-Aware-Prediction-Space-Recursive-Controller) · [Figure ↗](https://tyui99.github.io/images/research/gain-aware.png)

#### About

I’d love to hear about the tools you build, especially the moments when you wish they’d get out of the way.<br>
[Email](mailto:jingzhizhang569@gmail.com) · [LinkedIn](https://www.linkedin.com/in/jiachi-zhang-8946b8388/)
