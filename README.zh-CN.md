<h2 align="center">你好，我是 <a href="https://tyui99.github.io/">张伽弛</a> 👋</h2>
<p align="center"><img src="assets/focus.svg" width="680" alt="Human–AI interaction · Multimodal learning · Efficient AI systems"></p>
<p align="center"><a href="https://tyui99.github.io/">学术主页</a> · <a href="https://scholar.google.com/citations?user=4BDSTP8AAAAJ">Scholar</a> · <a href="https://tyui99.github.io/files/Jiachi_ZHANG_CV.pdf">简历</a> · <a href="mailto:jingzhizhang569@gmail.com">邮箱</a> · <a href="README.md">English</a></p>

朋友们叫我 **Jacky**。我在华南理工大学读信息工程，喜欢研究人怎么协作，也想弄清 AI 怎么才能帮上忙，又不打扰人。

- 🎙️ 排练时有用的一句提醒，开拍后可能毁掉一条镜头。**AI 怎样判断何时开口？**
- 🛠️ 我也关心模型在真实设备上跑得怎么样，从眼镜端的语音交互到海光 DCU 上的推理。
- 🎵 我带过学院艺术团，爱唱方大同的歌，也常打篮球和乒乓球。

#### 项目

<table>
<tr>
<td width="49%"><a href="https://github.com/tyui99/SceneSync"><img src="assets/scenesync.webp" width="400" alt="SceneSync"></a></td>
<td><b><a href="https://github.com/tyui99/SceneSync">SceneSync</a></b><br>导演在眼镜实时画面里标出道具，场务通过语音追问并拍照回传。<br><a href="https://tyui99.github.io/SceneSync/">在线体验</a> · <a href="https://www.bilibili.com/video/BV12NCyzfEof/">43 秒实录</a></td>
</tr>
<tr>
<td width="49%"><a href="https://github.com/tyui99/k100-omni-asr"><img src="assets/hygon.svg" width="400" alt="Omni ASR"></a></td>
<td><b><a href="https://github.com/tyui99/k100-omni-asr">Omni ASR</a></b><br>在海光 DCU 上用 SGLang-Omni 跑通 Qwen3-ASR，对比前缀缓存开关对输入量的影响。<br><a href="https://github.com/tyui99/k100-omni-asr/blob/main/docs/reproduction.md">复现</a> · <a href="https://github.com/tyui99/k100-omni-asr/blob/main/results/README.md">实测数据</a></td>
</tr>
</table>

<details>
<summary>展开看导演台和眼镜如何配合</summary>

![从派单到确认的双端模拟演示](https://raw.githubusercontent.com/tyui99/SceneSync/main/docs/readme/flow-zh.webp)

助手根据任务记录区分「还没拍」和「已回图、等核验」。最后由导演决定是否通过。[查看实现](https://github.com/tyui99/SceneSync)

</details>

<details>
<summary>展开看缓存对照和测量边界</summary>

同一张 K500SM_AI，同一段 4.62 秒音频。每组预热一次，再顺序请求十次。

| 前缀缓存 | 每次新增输入 token | 耗时中位数 |
| --- | ---: | ---: |
| 开启 | 1 | 559.5 ms |
| 关闭 | 78 | 551.2 ms |

单一样本、固定顺序，无法据此判断普遍的加速效果。[逐次计时](https://github.com/tyui99/k100-omni-asr/blob/main/results/nocache.json)

</details>

#### 研究

两篇一作论文都在研究如何用少量参数细化医学图像分割结果。

<p align="center"><a href="https://tyui99.github.io/#research"><img width="510" src="assets/research.svg" alt="Mask refinement · schematic animation"></a></p>

**RIGS-Refiner** · APSIPA ASC 2026 · **口头报告**<br>
用 519 个参数识别息肉分割结果中更需要修正的区域。 [论文 ↗](https://arxiv.org/abs/2607.03058) · [代码 ↗](https://github.com/tyui99/RIGS-Refiner) · [架构图 ↗](https://tyui99.github.io/images/research/rigs-refiner.jpg)

**Gain-Aware Controller** · ICONIP 2026<br>
用 189 个参数跟踪预测不确定性，在七种骨干网络上细化分割结果。 [论文 ↗](https://arxiv.org/abs/2607.03062) · [代码 ↗](https://github.com/tyui99/Gain-Aware-Prediction-Space-Recursive-Controller) · [架构图 ↗](https://tyui99.github.io/images/research/gain-aware.png)

#### 关于我

欢迎来聊交互智能、开源项目，或者你在片场遇到的协作难题。<br>
 [联系我](mailto:jingzhizhang569@gmail.com) · [LinkedIn](https://www.linkedin.com/in/jiachi-zhang-8946b8388/)
