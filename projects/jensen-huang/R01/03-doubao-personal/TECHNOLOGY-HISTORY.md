# TECHNOLOGY-HISTORY — JH-R01-03-RC2 / P2

日期：2026-12-06  
写法：技术史不是产品年表，而是**问题、选择、团队、失败、反馈与长期不确定性**。  
证据：沿用 P1 的 S01–S29；本阶段新增 AlexNet 原文 PDF 与 2026 CEO transition exhibit，不重复全文处理既有访谈。

## 1. 共同创业：先选择“什么问题值得解”，再选择芯片

1993 年的核心判断不是“显卡会更大”，而是通用 CPU 无法高效覆盖所有计算密集型工作负载，专用加速流水线可能有长期价值。黄仁勋在 CHM 中把当时路线分为两类：一类依靠通用处理器和软件算法，另一类为特定应用建立专用加速管线；三位共同创始人选择了后者，但同时又试图保留类似通用计算的跨代软件兼容性。[S01, pp.6–8](https://www.computerhistory.org/collections/catalog/102809034)

这里有两个相互牵制的要求：

- **专用**：针对像素等具体工作负载建立 bespoke pipeline，换取效率。
- **可持续**：硬件和算法都会变，软件投资不能每代作废，因此需要虚拟化接口和统一驱动架构。

这不是黄仁勋一人的设计。CHM 明确把统一驱动/虚拟化架构的思路归于 **Curtis Priem、David Rosenthal、Chris Malachowsky**；IEEE 的 NV1 技术史也分别记录 Priem/Rosenthal 的架构角色与 Malachowsky 的工程角色。[S01, pp.6–7](https://www.computerhistory.org/collections/catalog/102809034)、[S15](https://www.computer.org/publications/tech-news/chasing-pixels/nvidias-quadratic-processor-the-nv1)

因此，“共同创业”的叙事价值不在于餐厅传奇，而在于三种能力的互补：图形与系统经验、芯片与工具经验、架构与工程执行。Denny's 是讨论场所，1993 年 4 月的法律注册是公司文件事实，两者不能混成一个戏剧动作。[S06](https://www.nvidia.com/en-us/about-nvidia/corporate-timeline/)、[S14](https://d18rn0p25nwr6d.cloudfront.net/CIK-0001045810/45639d72-a351-401c-ac80-4a14b9d68ca0.pdf)

## 2. NV1 到 RIVA 128：工程合理性与生态现实发生冲突

NV1 的技术选择有明确的成本逻辑：在内存昂贵、CPU 浮点能力有限的条件下，用曲面减少三角形需求，用 forward texturing 和无 Z-buffer 降低内存及带宽压力。问题不在于工程师“不懂技术”，而在于这些优化把复杂度转嫁给了开发者，并与正在形成的 DirectX/三角形生态错位。[S01, pp.9–10](https://www.computerhistory.org/collections/catalog/102809034)、[S15](https://www.computer.org/publications/tech-news/chasing-pixels/nvidias-quadratic-processor-the-nv1)

黄仁勋后来把结论压缩为 “We got it exactly wrong”，但完整教训有三层：

1. **局部效率不等于平台可采用性**。如果开发者难以实现想法，再省晶体管也没有市场。
2. **合同现金流可能锁定错误路线**。Sega 项目既是资金支持，也是方向约束；解约和请求资金支持是同一个艰难决策的两面。
3. **转向必须改变工程方法，而不只是改规格**。团队引入 Ikos 仿真器，在 tape-out 前做软硬件协同验证，把“给定芯片问需要多久”改成“给定剩余时间问怎样完成”。[S01, pp.10–11](https://www.computerhistory.org/collections/catalog/102809034)

RIVA 128 的意义因此不是“下一款更成功的产品”，而是新技术路线与新反馈闭环第一次同时奏效。公司年表称其前四个月出货超过一百万，属于公司口径；IEEE 独立技术史支持它成为公司转折点，但不把后续成功解释成注定。[S06](https://www.nvidia.com/en-us/about-nvidia/corporate-timeline/)、[S16](https://www.computer.org/publications/tech-news/chasing-pixels/famous-graphics-chips-nvidias-riva128/)

本阶段仍不写死 Sega 付款金额：没有合同或付款原件，500 万/700 万美元等二手数字不能进入事实层。

## 3. “GPU”与可编程化：一个类别术语背后的长期积累

1999 年 GeForce 256 被 NVIDIA 定义为首款 “GPU”，其定义包含单芯片上的变换、光照、三角形设置与渲染等能力。准确写法是“NVIDIA 以 GPU 命名并定义这一产品类别”，而不是“此前不存在图形处理器”。[S06](https://www.nvidia.com/en-us/about-nvidia/corporate-timeline/)

真正影响后续计算路线的是可编程化：图形管线不再只是固定功能，开发者可以通过软件表达更多效果。CHM 中，黄仁勋把这条线描述为从图像渲染走向物理模拟：先让虚拟世界看起来正确，再让粒子、流体和其他物理过程“活起来”。Cg 是对 32 位浮点单元和可编程着色能力的一次高层语言表达，后来演进到 CUDA。[S01, pp.11–12](https://www.computerhistory.org/collections/catalog/102809034)

这条链说明 GPU 的历史不是单点“发明时刻”，而是固定管线、可编程着色、驱动与编译工具、开发者生态、内存和并行架构共同演进的结果。

## 4. CUDA：技术选择也是财务与组织风险

CUDA 的选择不是把“显卡拿去跑 AI”这么简单，而是把 GPU 变成更通用的加速计算平台，同时保持足够高的加速效率。CHM 提到公司内部研究者推动共享内存、SM 等概念，外部早期应用包括 CT 重建、图像处理、地震处理；Schlumberger、WesternGeco 和 Oak Ridge 等科学计算用户提供了不同于游戏市场的反馈。[S01, pp.11–13](https://www.computerhistory.org/collections/catalog/102809034)

风险在于：**先有平台和装机基础，还是先有应用与市场？** 加速计算如果没有算法和应用，就没有值得加速的工作负载；如果没有硬件与软件装机基础，开发者又不愿投入。黄仁勋把它称为技术创造与市场创造必须同时发生的“鸡与蛋”问题。[S01, pp.8–9](https://www.computerhistory.org/collections/catalog/102809034)

Stanford 2024 中，他回顾说 CUDA “wasn't a good idea”，公司为此付出约 60 亿美元代价，投资者担心利润率并惩罚股价；公司仍然“put CUDA on every single GPU”，直到研究者和深度学习到来。这里的 60 亿美元是**本人回顾性估计**，不是本阶段重新审计的成本数字；但它清楚说明当时并非显而易见的必胜投资。[S07](https://www.gsb.stanford.edu/insights/jensen-huang-how-use-first-principles-thinking-drive-decisions)

CUDA 的长期意义由团队与生态共同形成：架构研究者、编译器和驱动团队、库与框架维护者、科学计算用户、大学研究者、制造与系统伙伴都在其中。不能把 CUDA 写成黄仁勋个人在一次演讲中凭空发明的工具。

## 5. AlexNet：研究突破与硬件限制共同塑造方法

2012 年论文的作者为 **Alex Krizhevsky、Ilya Sutskever、Geoffrey Hinton**。本阶段直接取得 NeurIPS 原文 PDF，而不是只引用摘要页。[原文 PDF](https://proceedings.neurips.cc/paper/2012/file/c399862d3b9d6b76c8436e924a68c-Paper.pdf)

原文给出的关键事实是：

- 网络有 6000 万参数、65 万神经元，五个卷积层和三个全连接层。
- 两块 **GTX 580 3GB** 上训练五到六天；显存限制是把网络拆到两块 GPU 的直接原因。
- 两块 GPU 各承担一半 kernels，并只在特定层通信，是在计算量与通信开销之间做的工程折中。
- ReLU 用于缩短训练时间；dropout、数据增强和 GPU 高度优化的二维卷积共同使大规模训练可行。
- ILSVRC-2012 的 top-5 测试错误率为 15.3%，论文列出的第二名是 26.2%。（原文 PDF pp.1–3、5）

这些细节把“AI 革命”从抽象必然性拉回具体约束：研究者并非先有无限算力再设计模型，而是在 3GB 显存、训练时间和通信开销中调整网络。与此同时，ImageNet 数据集、此前 CNN 研究、ReLU 相关研究、公开 cuda-convnet 代码和竞赛生态都不可被“某公司送了一台机器”的叙事抹掉。

**来源异常保留**：NeurIPS 摘要网页与本阶段下载的论文 PDF 在训练图片数、神经元数、全连接层数和部分错误率上呈现不同文本；技术细节以论文 PDF 为准，网页差异不静默合并。[摘要页](https://proceedings.neurips.cc/paper/2012/hash/c399862d3b9d6b76c8436e924a68c-Abstract.html)

## 6. DGX 与现代加速计算：从芯片到系统与反馈闭环

2016 年首台 DGX-1 交付 OpenAI，有 Stanford 与 CBS 的相互印证。其历史意义不应只写成一次名人交付，而应理解为产品形态变化：研究者需要的不只是 GPU 芯片，而是可立即投入训练的集成系统、软件栈与支持体系。[S07](https://www.gsb.stanford.edu/insights/jensen-huang-how-use-first-principles-thinking-drive-decisions)、[S13](https://www.cbsnews.com/news/meet-nvida-ceo-jensen-huang-company-powering-ai-today-60-minutes-transcript/)

黄仁勋后来用 “from it came ChatGPT” 回顾这次交付。它是重要的当事人观点，但不是技术因果的完整证明。现代生成式 AI 还依赖后续模型研究、数据、训练方法、更多计算系统、网络和工程团队；不能拍成“一台 DGX-1 直接生成 ChatGPT”。

现代加速计算的基础设施因此至少包含：

- GPU/CPU/内存与互连；
- 驱动、编译器、CUDA、库与框架；
- 整机、数据中心、供电与散热；
- 开发者、研究者、用户与公开数据集；
- 制造、供应链和持续资本投入。

这套系统的护城河既是硬件性能，也是反馈速度：真实工作负载改变软件，软件又改变下一代硬件和系统设计。它与 NV1 时代学到的“开发者采用性”和“流片前协同验证”具有连续性，但规模和外部依赖性都远大于早期图形芯片。

## 7. AI 基础设施的社会影响：能力扩张与责任同时发生

CHM 2024 中，黄仁勋把 AI 的变化分为计算层、软件开发方法层和应用/算法层，并明确说能力是 “two-edged sword”。他同时提到数据治理、偏差与有害内容、合成数据、对齐、guardrails、可解释性，以及机器人和自动驾驶带来的物理安全问题。[S01, pp.13–14](https://www.computerhistory.org/collections/catalog/102809034)

因此，社会影响不能只写“算力推动进步”，也不能只写“算力带来垄断”。可核的叙事张力是：

- **科学计算与产业应用**获得新工具，但收益依赖数据、人才、资金和场景，不会自动平均分配。
- **软件生产方式改变**，但偏差、安全、可解释性和治理成本同步上升。
- **平台生态降低开发门槛**，也提高对硬件、软件和供应链集中度的依赖。
- **物理 AI 把错误带出屏幕**，安全要求不再只是内容审核，而包括功能安全、冗余和现实环境测试。

这些判断是对当事人表述与技术结构的分析，不应伪装成已经解决的结论。AI 基础设施仍处在快速变化中，早期 CUDA 的长期不确定性并没有消失，只是换成了能源、供应链、治理、安全和公共责任的新形式。

## 8. 可供后续剧本使用的事实原则

1. 把“选择”写在“结果”之前：1993 不知道 GPU 会成为 AI 基础设施，2006 也不知道深度学习何时到来。
2. 把团队写进技术节点：Priem、Malachowsky、Rosenthal、内部研究者、AlexNet 作者和外部用户都不能消失。
3. 把失败写成具体工程与组织问题，不写抽象的“坚持就会成功”。
4. 把当事人回溯性总结与当时可知的证据分开。
5. AMD 起始年、Oneida 地点、Sega 金额、参考片哈希继续保留各自冲突；本文件没有为了叙事顺滑作单方面选择。

## 本阶段新增/复核来源

- AlexNet 原文 PDF：`sources/rc2/alexnet-2012.pdf`，SHA-256 `90137160C57217953D5F61857E64CA58E85F06E1B13B4F475C918B1B582B9771`；只提取相关页到 `alexnet-2012-selected.txt`。
- 2026 CEO transition exhibit：`https://www.sec.gov/Archives/edgar/data/1045810/000104581026000082/nvidiaannouncesceotransiti.htm`；没有 Jensen 个人辞职引语。
- Bloomberg 个人声明 PDF：直接请求 404，标记 BLOCKED，未引用。
