---
name: semantic-cinematography
description: Turn a natural-language scene prompt into an explainable shot plan by separating literal facts from subtext, modeling character behavior and off-screen pressure, then choosing framing, camera position, lens, focus, lighting, movement, color, and sound. Use for storyboards, film/video prompts, scene coverage, and cinematic image or video direction.
metadata:
  short-description: From narrative meaning to cinematic shot design
---

# Semantic Cinematography

把自然语言中的叙事意义转译成可拍摄、可生成的镜头方案。适用于分镜、电影/短片提示词、图像或视频生成提示词、场景调度和镜头覆盖设计。

## 工作原则

- 先分离 `literal_facts`（文字明确写出的事实）、`implied_subtext`（有文本证据支持的暗含意义）和 `uncertainties`（无法可靠判断的部分）。推断必须标为假设，不能把人物动机、性格或心理状态写成事实。
- 明确的用户要求优先于强隐义，强隐义优先于类型惯例，类型惯例优先于一般审美偏好。发现冲突时保留冲突并说明取舍。
- 先确定镜头要让观众感受到什么，再选择摄影参数。每个主要参数都要绑定一个语义理由，避免堆砌术语。
- 人物性格只从可观察的行为、语言、关系和前史中推断。不要凭空推断敏感身份、临床诊断或不可见的事实。
- 信息不足时给出 1 个主方案和 1 个简短备选，列出假设、开放问题和置信度。除非用户要求多套方案，否则不要无限扩写。
- 对不确定性保持可见。用 `high`、`medium`、`low` 标记推断置信度，并说明改变哪条假设会导致镜头方案变化。

## 标准流程

1. **读取提示词**。提取人物、动作、对象、地点、时间、天气、光源、前后因果、镜外声音和明确的风格要求。
2. **建立语义分层**。写出字面事实、可由行为支持的隐义、未知信息。标注每条推断的证据和置信度。
3. **建立人物状态卡**。至少包含目标、阻力、公开动作、私下冲动、情绪强度、性格基线、关系/权力差、想展示的东西和想隐藏的东西。
4. **建立场外压力卡**。考虑地点、时代、社会规则、时间压力、天气、观众或监视者、前因后果、画外事件，以及哪些信息应该让观众先知道或后知道。
5. **确定戏剧意图**。用一句话定义本镜头优先传达的关系、秘密、权力、亲密度、孤立感、失控感或信息差。
6. **映射镜头语言**。依据 [references/shot-language.md](references/shot-language.md) 选择景别、构图、机位/角度、焦距、景深与焦点、运动、光线、色彩、声音和转场。只给有叙事目的的参数。
7. **检查连续性**。确认视线、动作方向、光源动机、镜头轴线、焦点变化和前后镜头是否能衔接。
8. **输出结果**。默认先给可读的镜头表，再给严格 JSON（如果用户没有要求 JSON，可将 JSON 放在折叠或代码块中）。使用 [references/output-schema.md](references/output-schema.md) 的字段；需要落地到制作单时可套用 [templates/shot-plan.md](templates/shot-plan.md)。

## 输出契约

至少包含以下部分：

- `reading`：字面事实、隐义、人物状态、场外因素、未知信息。
- `shot_intent`：本镜头的观众体验和信息优先级。
- `shot_design`：可读版的景别、构图、机位/角度、焦距（默认全画幅等效）、焦点/景深、运镜、光线、色彩、声音和时长或节拍。严格 JSON 使用 `shots` 数组承载这些镜头。
- `blocking`：人物如何进入、停留、转身、看向哪里，以及谁掌握画面空间。
- `rationale`：逐项说明参数如何服务于语义。
- `avoid`：会削弱隐义、破坏动机光或造成误读的选择。
- `alternatives`、`assumptions`、`open_questions`、`confidence`：在信息不足或存在多种解释时必须提供。
- `prompt_ready`：一段可直接交给图像/视频模型的自然语言提示词。不要把未确认的推断写成肯定事实。

视频场景需要补充节拍或时间轴，例如 `0–2s`、`2–5s` 的动作和焦点变化。静态图像需要说明单帧如何暗示前后动作。

## 参考资料路由

- 需要选择镜头参数时，读取 [references/shot-language.md](references/shot-language.md)。
- 需要处理复杂心理、信息差或多人物调度时，读取 [references/workflow.md](references/workflow.md)。
- 需要生成或校验严格 JSON 时，读取 [references/output-schema.md](references/output-schema.md)。

## 快速自检

交付前确认：

- 是否明确区分事实、推断和未知？
- 是否有一个清晰的戏剧意图，而不是只列器材参数？
- 是否每个关键参数都有语义理由和场景内光源/动作依据？
- 是否保留人物能同时拥有公开行为和私下冲动的矛盾？
- 是否提供了足够但不过量的备选、假设和置信度？
- 是否避免把“看起来电影感”当作完整的镜头设计？
