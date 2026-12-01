<a id="论文选读"></a>

# 论文选读

本附录按写作中会遇到的问题编排十五篇英文论文和五篇中文论文。题名链接通向期刊或 DOI，每篇都指出可先读的位置。部分条目另附公开稿，访问和页码可能因版本而异。写自己的文章时，可以先看那里承担了什么论证任务，再读邻近文字和必要的前提。同一术语在不同论文中的含义可能有别，对读时要留意各自的定义。

<a id="现象干预和仿真的证据各能说什么"></a>

## 现象、干预和仿真的证据各能说什么

**现象怎样从图中显现？** Sugiyama 等的 [Traffic jams without bottlenecks—experimental evidence for the physical mechanism of the formation of a jam](https://doi.org/10.1088/1367-2630/10/3/033001)（*New Journal of Physics*，2008，10：033001）将非线性交通流问题带到真实环道。来自名古屋大学、大阪大学等机构的作者用实验排除了几何瓶颈。读第 5—7 页图 3—5，可见图 3 如何显示车流形成停车簇，图 4 如何用轨迹显示波向后传播，图 5 又如何提供公路观察作比较。[机构库出版稿](https://ir.library.osaka-u.ac.jp/repo/ouka/all/93262/NewJPhys_10_033001.pdf)可供查阅。这组图帮助作者分别交代实验中发生了什么，以及外部观察与实验所得相容到什么程度。

**怎样写干预前后的比较？** 与上文的现象实验对读，Stern 等在 [Dissipation of stop-and-go waves via control of autonomous vehicles: Field experiments](https://doi.org/10.1016/j.trc.2018.02.005)（*Transportation Research Part C: Emerging Technologies*，2018，89：205–221）中，让一辆受控车参与环道混合车流。跨机构团队将交通流分析、控制和车辆实现接在一起。第 4.2 节的图 3—5 和第 217 页表 3 展示车辆轨迹、速度波动及比较区间。表中比较的是无控制时第一次出现波的区间和有控制时表现最好的区间，结果应连同这一选择报告。[作者团队公开版](https://lab-work.github.io/download/stern2018dissipation.pdf)保留原刊图表。两篇都用轨迹图，前者说明现象可以发生，后者比较干预下的变化。

**真实数据进入仿真后，还能怎样表述？** 西北工业大学和东南大学的董长印等在 [考虑减缓交通振荡的混合队列控制方法](https://transport.chd.edu.cn/cn/article/doi/10.19818/j.cnki.1671-1637.2024.06.015)（《交通运输工程学报》，2024，24：212–229）中研究混合队列。第 218—219 页图 4—5 用实测轨迹分析速度扰动的频带。第 223—225 页图 10 和表 2 中，一些车辆按实测轨迹运动，控制车辆的响应则由仿真生成。写作时可以说清数据用于选取什么、仿真产生了什么，并把模型油耗和替代安全指标交代给读者。

Wang Jingyao 等的 [Knowledge-guided self-learning control strategy for mixed vehicle platoons with delays](https://doi.org/10.1038/s41467-025-62597-x)（*Nature Communications*，2025，16：7705）把交通建模、车辆工程和学习控制结合起来，处理人驾车行为和变化时延。先看图 1—2 里问题与方法的对应，再看结果部分图 3—6、图 8 和图 10 如何分别安排基线、时延和换道情景。各图报告所设仿真中的多指标表现。与 Stern 等的现场干预、下文 Besselink 和 Johansson 的条件性定理对读，可以辨认三类证据各自支持的工程判断。

<a id="数据怎样成为描述预测与测量"></a>

## 数据怎样成为描述、预测与测量

**多地结果怎样放在一起？** Saberi 等的 [A simple contagion process describes spreading of traffic jams in urban networks](https://doi.org/10.1038/s41467-020-15353-2)（*Nature Communications*，2020，11：1616）结合城市交通与网络科学。Results 中的 “Empirical evidence” 和图 2—3 先定义拥堵路段比例，再把六座城市放到共同尺度下比较。较小阈值下传播与恢复的比值较为接近，阈值增大后结果更分散。写多场景论文时，可以先交代统一的比较量，再报告一致与不一致出现的条件，并把对已发生过程的拟合与独立预测分开。

**相关关系何时能用于预警？** Duan 等的 [Spatiotemporal dynamics of traffic bottlenecks yields an early signal of heavy congestions](https://doi.org/10.1038/s41467-023-43591-7)（*Nature Communications*，2023，14：8002）可与 Saberi 等对读。图 3 用整个增长过程得到的量描述拥堵规模，图 4 改用最初几分钟已可得到的增长速度，图 6 再按时间窗和规模阈值检验预测表现。作者需要提前给出判断时，可以先检查每个变量在决策时刻是否可用。等待更久可能提高区分度，也会减少提前量，跨日测试则为进一步检验提供了起点。

**分类和问卷之间怎样留下可追踪的路径？** 窦文悦等的 [无人驾驶安全风险的识别与度量研究](https://www.engineering.org.cn/sscae/CN/1160090559584985201)（《中国工程科学》，2021，23：167–177）由管理学与人工智能领域的作者合作完成，以案例访谈和两轮问卷组织测量。第 170—171 页表 1 展示部分概念编码和来源数量，表 2 把范畴接到度量因子与题项数。第四节区分试调查和正式调查，后者有 3153 份有效答卷，各模型分析还经过筛选。这条路径让读者能追查分类和量表检验各自的依据。

<a id="同叫稳定怎样说清定义与条件"></a>

## 同叫稳定，怎样说清定义与条件

同一个性质名称可能指向初始状态、指定输入输出，或每个环节受到外扰时的不同问题。下面三篇依次改变了问题，也改变了需要交代的保证。

Swaroop 与 Hedrick 的 [String Stability of Interconnected Systems](https://doi.org/10.1109/9.486636)（*IEEE Transactions on Automatic Control*，1996，41：349–357）从相互连接的系统出发。两位作者研究过非线性车队建模，第 V 节的跟驰算例把这一理论问题带回车辆。先读第 II 节定义 1—3 和定理 1，留意状态、初值及跨链长的统一性，再看算例如何调用充分条件。写理论结论时，读者需要知道所保证的是哪个量、对多长的系统成立。

Ploeg 等的 [Lp String Stability of Cascaded Systems: Application to Vehicle Platooning](https://doi.org/10.1109/tcst.2013.2258346)（*IEEE Transactions on Control Systems Technology*，2014，22：786–793）把输入、输出和范数摆在定义中。第 IV-A 节的普通定义同时包含外部参考输入与初始偏差，严格版则在平衡初值下要求相邻输出范数不增加。第 IV-B 节定理 1 给普通版以充分条件，对严格版给出相应条件下的充要判据。来自 TNO 和埃因霍温理工大学的作者在第 VI 节图 5—6 中报告六车频率估计和响应，也说明低频增益接近 1 且估计误差影响冲激响应，因此没有继续做 L∞ 实测。[作者最终稿](https://research.tue.nl/files/73899014/Ploeg_2014_Lp_String_Stability_of_Cascaded_Systems_Application_to_Vehicle_Platooning.pdf)的分页与原刊不同，可按节和图查找。定义、判据与试验因此各有清楚的工作范围。

Besselink 与 Johansson 的 [String Stability and a Delay-Based Spacing Policy for Vehicle Platoons Subject to Disturbances](https://doi.org/10.1109/tac.2017.2682421)（*IEEE Transactions on Automatic Control*，2017，62：4376–4391）进一步允许各车受到外扰。第 II 节图 1—2 先解释间隔策略面对的工程问题，第 III 节定义 3 和定理 2 再交代小初值、小扰动及不依赖链长的界。读者可以看这两位网络化控制研究者怎样把局部系统的条件传到整体结论，随后再把第 V 节数值示范放回这些条件下理解。[作者公开版](https://people.kth.se/~kallej/papers/vehicle_tac17bess.pdf)可供查阅。

**新模型与旧模型怎样比较？** 北京交通大学系统科学所的王涛等在 [多速度差模型及稳定性分析](https://wulixb.iphy.ac.cn/article/doi/10.7498/aps.55.634)（《物理学报》，2006，55：634–640）中讨论交通流模型。第 635 页式（3）—（5）先给基线模型、新增的速度差信息和共同基态。第 636 页式（23）—（28）及图 1 将稳定条件、旧模型特例和同坐标下的边界接起来。写建模增量时，可以让读者沿着改了哪一项、在什么状态下分析、与旧模型怎样比较的路径核查，图 2 则展示给定条件下的数值演化。

**不同稳定判据怎样分开写？** 边有钢等的 [基于双向多车跟随式拓扑的混合车辆队列稳定性研究](https://zgglxb.chd.edu.cn/CN/10.19721/j.cnki.1001-7372.2022.03.006)（《中国公路学报》，2022，35：66–77）发表于网联车辆控制与运行优化栏目。第 68 页图 1 先交代车辆和信息连接，第 71 页式（24）—（26）及邻文再区分传递函数的依赖关系、闭环稳定和首尾稳定判据。第 72 页图 5 与表 1 给出特定参数和扰动频率下的比较。引用表中百分比时，写明分母与工况，读者便能将它与全频率判据区分开。

<a id="怎样支持更准更快覆盖更广"></a>

## 怎样支持“更准、更快、覆盖更广”

**从总体判断回到比较坐标。** Bi 等的 [Accurate medium-range global weather forecasting with 3D neural networks](https://doi.org/10.1038/s41586-023-06185-3)（*Nature*，2023，619：533–538）由华为云团队开发并评估预测系统。图 2 按气象变量、预报时效和误差指标比较结果，并注明部分基线只覆盖部分变量。图 4 另以气旋路径展示一项具体任务。读这篇论文时，可以练习把“更准确”还原为资料、时效、指标和基线。文中训练与测试使用再分析资料，速度和准确度也分别需要交代。

Bodnar 等的 [A foundation model for the Earth system](https://doi.org/10.1038/s41586-025-09005-y)（*Nature*，2025，641：1180–1187）由微软研究院联合大气、海洋等领域研究者完成。图 1 说明共同框架和适配，图 2—5 分别为空气污染、海浪、热带气旋路径和高分辨率天气安排比较。与 Bi 等对读时，留意方法每增加一项任务，就需要交代该任务的对象、数据和同类基线。一个具体风暴案例则可以和成组评价一起读。论文中的预测仍依赖传统资料同化提供初值。

**速度比较要把哪些成本算进去？** Hollmann 等的 [Accurate predictions on small data with a tabular foundation model](https://doi.org/10.1038/s41586-024-08328-6)（*Nature*，2025，637：319–326）图 4 区分默认方法、调参方法及不同时间预算，图 5 再按数据特点和耗时拆开结果。Hollmann、Müller 和 Hutter 等持续研制这一模型，本篇展示的是该版本在小型表格任务上的比较。写“更准且更快”时，可分别交代预训练投入、针对新任务的调参与预测时间，并保留方法在哪些数据状态下表现较差。

<a id="综述和反例怎样帮助读者作判断"></a>

## 综述和反例怎样帮助读者作判断

**旧指标漏掉的现象，怎样让读者看见？** Trefethen 的 [Pseudospectra of Linear Operators](https://doi.org/10.1137/S0036144595295284)（*SIAM Review*，1997，39：383–406）延续作者对矩阵伪谱的研究，将谱信息与有限时间行为的区别展开到算子例子。第 5 节例 9、图 9 和定理 5 把流动算子的暂态增长与伪谱给出的增长下界放在一起。下界、图上读数和实际峰值各有不同职责。作者先展示旧判断何处不够，再引入新的判断量，这也为引言提供了一种具体的问题展开方式。[作者公开版](https://people.maths.ox.ac.uk/trefethen/publication/PDF/1997_72.pdf)可供查阅。

Stüdli 等的 [From vehicular platoons to general networked systems: String stability and related concepts](https://doi.org/10.1016/j.arcontrol.2017.09.016)（*Annual Reviews in Control*，2017，44：157–172）从车队走向一般网络，并用反例区分同名概念。第 2.3 节图 4 构造出只看末端可满足一种稳定定义、整体输出却不满足另一种定义的系统，图 5 再整理关系。与 Trefethen 对读，可看两个反例怎样把抽象的区别变成可核查的问题。讨论向一般网络推广时，再交代拓扑和输出量。

Feng 等的 [String stability for vehicular platoon control: Definitions and analysis methods](https://doi.org/10.1016/j.arcontrol.2019.03.001)（*Annual Reviews in Control*，2019，47：81–97）与 Stüdli 等同刊同题，来自车辆建模与控制领域的作者着力连接定义关系和方法选择。第 5 节图 3 与定理 1 给出条件下的等价或推出关系，第 6.4 节图 4 按分析目的组织方法。写概念综述时，可以先建立共同的比较尺度，再用条件明确的关系代替逐篇罗列，并让读者沿图回到定理假设。

**分类之后，综述怎样回答一个实质问题？** Tang 等的 [Deep Reinforcement Learning for Robotics: A Survey of Real-World Successes](https://doi.org/10.1146/annurev-control-030323-022510)（*Annual Review of Control, Robotics, and Autonomous Systems*，2025，8：153–188）将机器人能力、问题、方法和现实成功程度作为四条分类轴。第 3.4 节把报告的验证程度从仿真分到实机测试和商业产品，第 4 节按能力讨论案例，第 5 节回到共同难题。写“真实可用”时，这种安排提醒读者分别看任务、环境和已有验证程度。综述以成功案例为材料，成熟度分级依据各论文报告的试验作出。

马万经、李金珏与俞春辉的 [智能网联混合交通流交叉口控制：研究进展与前沿](https://zgglxb.chd.edu.cn/CN/10.19721/j.cnki.1001-7372.2023.02.002)（《中国公路学报》，2023，36：22–40）出自长期研究交通信号控制的同济大学团队。第 24 页图 1 把数据环境与控制模式作为分类坐标。第 30—31 页表 6 比较干线场景中的控制模式、协同与效益，邻文指出哪些总体交通效益仍缺研究。第 34—35 页图 14 及结语进一步说明个体或车队目标与总体信号控制目标可能竞争。分类由此通向一个具体研究问题，所列不足也有其文献范围。

<a id="写作研究与理论来源"></a>

## 写作研究与理论来源

本节集中列出本书采用的写作研究与理论原典，可沿各条目中的条文和来源链接对照书内用法与原义。前述二十篇论文选读按写作问题独立编排。

- Asif Agha（2007）。[*Language and Social Relations*](https://assets.cambridge.org/052157/1766/frontmatter/0521571766_frontmatter.htm)。Cambridge University Press。 [第一编定义 8.8](part1-08.md#定义-8.8)。
- Wayne C. Booth, Gregory G. Colomb and Joseph M. Williams（2008）。[*The Craft of Research*](https://doi.org/10.7208/chicago/9780226062648.001.0001)。第 3 版，University of Chicago Press。 [第一编定义 1.4](part1-01.md#定义-1.4)。
- Penelope Brown and Stephen C. Levinson（1987）。[*Politeness: Some Universals in Language Usage*](https://doi.org/10.1017/CBO9780511813085)。Cambridge University Press。 [第一编定义 8.8](part1-08.md#定义-8.8)。
- Herbert H. Clark and Susan E. Haviland（1977）。[*Comprehension and the Given-New Contract*](https://web.stanford.edu/~clark/1970s/Clark%2C%20H.H.%20_%20Haviland%2C%20S.E.%20_Comprehension%20and%20the%20given-new%20contract_%201977.pdf#page=1)。Roy O. Freedle 编，*Discourse Production and Comprehension*，第 1–40 页，Ablex Publishing Corporation。 [第一编定义 7.4](part1-07.md#定义-7.4)。
- Murray S. Davis（1971）。[*That's Interesting!: Towards a Phenomenology of Sociology and a Sociology of Phenomenology*](https://doi.org/10.1177/004839317100100211)。*Philosophy of the Social Sciences*，1（2），309–344。 [第一编定义 1.5](part1-01.md#定义-1.5)。
- Gérard Genette（1980）。[*Narrative Discourse: An Essay in Method*](https://cornellpress.cornell.edu/book/9780801410994/)。Jane E. Lewin 译，Jonathan Culler 作序，原著 1972 年出版，Cornell University Press。 [第一编定义 8.3](part1-08.md#定义-8.3)。
- George D. Gopen and Judith A. Swan（1990）。[*The Science of Scientific Writing*](https://www.jstor.org/stable/29774235)。*American Scientist*，78（6），550–558。 [第一编定义 7.4](part1-07.md#定义-7.4)。
- Ken Hyland（1998）。[*Hedging in Scientific Research Articles*](https://benjamins.com/catalog/pbns.54)。John Benjamins Publishing Company。 [第一编定义 8.7](part1-08.md#定义-8.7)。
- Ken Hyland（2005）。[*Stance and Engagement: A Model of Interaction in Academic Discourse*](https://doi.org/10.1177/1461445605050365)。*Discourse Studies*，7（2），173–192。 [第一编定义 8.7](part1-08.md#定义-8.7)。
- Bruno Latour（1987）。[*Science in Action: How to Follow Scientists and Engineers Through Society*](https://www.pedroferreira.net.br/wp-content/uploads/2024/02/LATOUR_1987_Science-in-action_BookHUP.pdf#page=3)。Harvard University Press。 [第一编定义 7.5](part1-07.md#定义-7.5)。
- J. R. Martin and P. R. R. White（2005）。[*The Language of Evaluation: Appraisal in English*](https://link.springer.com/book/10.1057/9780230511910)。Palgrave Macmillan。 [第一编定义 8.7](part1-08.md#定义-8.7)。
- Greg Myers（1989）。[*The Pragmatics of Politeness in Scientific Articles*](https://doi.org/10.1093/applin/10.1.1)。*Applied Linguistics*，10（1），1–35。 [第一编定义 5.7](part1-05.md#定义-5.7)。
- Daniel M. Oppenheimer（2006）。[*Consequences of Erudite Vernacular Utilized Irrespective of Necessity: Problems with Using Long Words Needlessly*](https://doi.org/10.1002/acp.1178)。*Applied Cognitive Psychology*，20（2），139–156。 [第二编步骤 4](part2-04.md#步骤-4)。
- James W. Pennebaker and Laura A. King（1999）。[*Linguistic Styles: Language Use as an Individual Difference*](https://doi.org/10.1037/0022-3514.77.6.1296)。*Journal of Personality and Social Psychology*，77（6），1296–1312。 [第二编步骤 2](part2-02.md#步骤-2)。
- Chaïm Perelman and Lucie Olbrechts-Tyteca（1969）。[*The New Rhetoric: A Treatise on Argumentation*](https://books.google.com/books/about/The_New_Rhetoric.html?id=5zRPAQAAMAAJ)。John Wilkinson and Purcell Weaver 译，原著 1958 年出版，University of Notre Dame Press。 [第二编操作 6.3](part2-06.md#操作-6.3)。
- Richard E. Petty and John T. Cacioppo（1986）。[*Communication and Persuasion: Central and Peripheral Routes to Attitude Change*](https://link.springer.com/book/10.1007/978-1-4612-4964-1)。Springer-Verlag。 [第一编定义 8.4](part1-08.md#定义-8.4)。
- Michael Silverstein（2003）。[*Indexical Order and the Dialectics of Sociolinguistic Life*](https://doi.org/10.1016/S0271-5309(03)00013-2)。*Language & Communication*，23（3–4），193–229。 [第一编定义 8.8](part1-08.md#定义-8.8)。
- Dan Sperber and Deirdre Wilson（1987）。[*Précis of Relevance: Communication and Cognition*](https://doi.org/10.1017/S0140525X00055345)。*Behavioral and Brain Sciences*，10（4），697–710。 [第一编定义 8.4](part1-08.md#定义-8.4)。
- Dan Sperber and Deirdre Wilson（1995）。[*Relevance: Communication and Cognition*](https://www.wiley-vch.de/en?isbn=9780631198789&option=com_eshop&title=Relevance&view=product)。第 2 版，原著 1986 年出版，Blackwell。 [第一编定义 8.4](part1-08.md#定义-8.4)。
- Meir Sternberg（1978）。[*Expositional Modes and Temporal Ordering in Fiction*](https://archive.org/details/expositionalmode0000ster)。Johns Hopkins University Press。 [第一编定义 8.3](part1-08.md#定义-8.3)。
- Meir Sternberg（1992）。[*Telling in Time (II): Chronology, Teleology, Narrativity*](https://www.jstor.org/stable/1772872)。*Poetics Today*，13（3），463–541。 [第一编定义 8.3](part1-08.md#定义-8.3)。
- John M. Swales（1990）。[*Genre Analysis: English in Academic and Research Settings*](https://shop.cambridge.org/english/product/2700033225)。Cambridge University Press。 [第一编定义 1.3](part1-01.md#定义-1.3)。
- John M. Swales（2004）。[*Research Genres: Explorations and Applications*](https://doi.org/10.1017/CBO9781139524827)。Cambridge University Press。 [第一编定义 5.5](part1-05.md#定义-5.5)。
- Stephen E. Toulmin（1958）。[*The Uses of Argument*](https://assets.cambridge.org/97805218/27485/frontmatter/9780521827485_frontmatter.pdf#page=3)。初版，Cambridge University Press。 [第一编定义 3.10](part1-03.md#定义-3.10)。
- Stephen E. Toulmin（2003）。[*The Uses of Argument*](https://doi.org/10.1017/CBO9780511840005)。更新版，Cambridge University Press。 [第一编定义 3.10](part1-03.md#定义-3.10)。
- Joseph M. Williams（1990）。[*Style: Toward Clarity and Grace*](https://s3.amazonaws.com/arena-attachments/1408171/244bf97521118f6fcbe692b0b98dcc7d.pdf#page=2)。University of Chicago Press。 [第一编定义 7.5](part1-07.md#定义-7.5)。
- Richard E. Young, Alton L. Becker and Kenneth L. Pike（1970）。[*Rhetoric: Discovery and Change*](https://archive.org/details/rhetoricdiscover0000youn)。Harcourt, Brace & World。 [第二编定式 6.1](part2-06.md#定式-6.1)。
