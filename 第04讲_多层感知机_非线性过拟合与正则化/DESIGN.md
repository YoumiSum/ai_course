# 第04讲｜多层感知机、过拟合与正则化

## 内容与教学目标
面向具备线性模型与梯度基础的大学学习者，沿 D2L 第4章的主线组织为五页精简课件：结构 → 非线性 → 过拟合的证据 → 权重衰减 → Dropout 与 Early Stopping。希望学生能解释多层感知机为什么需要激活函数，利用训练/验证曲线辨别过拟合，说明权重衰减和 Dropout 的作用，并理解基于验证集的提前停止策略。无真实训练结果，曲线一律注明“概念示意”。第05讲独立讲优化器，此处不引入优化器比较。

## 统一设计
- 画布1280×720，安全边距60；页眉60—90、标题110—170、主体190—600、页脚只放短来源或图注。
- 学术蓝：白底#FFFFFF与辅底#F7F9FC；主色#1E4FA8、深色#0E3F8C、中色#3D7BD9、浅底#E6EFF8/#F0F5FC；正文#1A2230、辅助#4A5568、分隔线#D6DCE5。图形与公式蓝白灰，不用未经实验支持的性能指标。
- 中文Microsoft YaHei、西文Arial；标题39px左右、正文20—23px、图注16—18px。页眉位置统一，主体图依次采用网络结构、激活函数、曲线、损失分解、Dropout遮蔽示意。
- 不生成图片资源：图形均为自己绘制的规范SVG，图的职责是解释机制而不是实验数据。无用户提供实测数据，图上不得出现具体准确率或优劣排行榜。

## 逐页设计
1. `title: 多层感知机如何表示非线性？`；`type: cover`；`role: hero`；`rhythm: peak`；`layout: 左主命题右网络拓扑`；`visual: 输入—隐藏层—输出层原生矢量示意`；`density: 约65字/图1/留白约30%`；`anti_pattern: 不把多层线性运算误称为非线性模型`；`description: 交代本讲三件事：网络怎样表达、何时过拟合、正则化如何约束。`
2. `title: 没有激活函数，多层仍等价于一层`；`type: content`；`role: supporting`；`rhythm: valley`；`layout: 左线性折叠、右ReLU折线`；`visual: ReLU横轴z纵轴a示意及两层表达式`；`density: 约90字/图1/留白约20%`；`anti_pattern: 不说ReLU能拟合一切而不考虑宽度与训练`；`description: 用W₂(W₁x+b₁)+b₂可折叠说明非线性激活必要；ReLU逐元素取max(0,z)。`
3. `title: 过拟合：训练更好，验证却变差`；`type: content`；`role: supporting`；`rhythm: valley`；`layout: 左曲线右证据及应对`；`visual: 同一训练过程的训练损失持续下降、验证损失先降后升概念示意`；`density: 约80字/图1/留白约22%`；`anti_pattern: 不把损失差距当作过拟合的唯一定义，不虚构实测指标`；`description: 训练集拟合与未见样本泛化不同；固定划分、同一评估方式下判断，强调验证集不能反向参与参数更新。`
4. `title: 权重衰减：对过大的权重加约束`；`type: content`；`role: supporting`；`rhythm: valley`；`layout: 左损失公式右结构权衡`；`visual: 训练损失与L2惩罚两部分结构图`；`density: 约75字/图1/留白约25%`；`anti_pattern: 不称权重越小越好，不混同所有优化器中的权重衰减实现`；`description: 在原损失上加入λ/2∥W∥²，λ调节约束，过强可欠拟合；可由验证集选择。`
5. `title: Dropout 与 Early Stopping：两种抑制过拟合的做法`；`type: ending`；`role: hero`；`rhythm: peak`；`layout: 左侧保持Dropout节点图，右侧压缩为训练、验证/推理、Early Stopping三段`；`visual: 原节点图不变，右侧简洁说明验证损失长期未改善时停止训练`；`density: 约105字/图1/留白约18%`；`anti_pattern: 不说推理时仍随机丢弃，也不把提前停止说成直接修改损失函数或保证最佳泛化`；`description: Dropout训练时随机屏蔽、评估时关闭；Early Stopping监控验证损失，设定耐心轮数，未改善则停止；如保存最佳检查点则可恢复那一轮参数。二者机制不同，都需用验证集谨慎选择。`
