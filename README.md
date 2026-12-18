# Semantic Cinematography

把提示词中的字面事实、暗含意义、人物动作和内心冲突，转译成可解释的分镜与摄影参数。

## 能做什么

- 从自然语言中分离事实、隐义和未知信息
- 结合人物目标、阻力、公开动作、潜在冲动、性格倾向、关系和权力差
- 把地点、时代、天气、社会规则、监视者、画外声音和前因后果纳入镜头选择
- 生成景别、构图、机位、角度、焦距、景深、焦点变化、运镜、光线、色彩、声音和转场
- 输出人类可读的分镜表和严格 JSON
- 为不确定解释提供假设、置信度和一个可控备选方案

它适合电影/短片分镜、图像或视频生成提示词、导演阐述和场景覆盖设计。它不会替代现场摄影、灯光、安全或版权判断。

## 安装为 Codex Skill

将整个仓库复制到：

```text
~/.codex/skills/semantic-cinematography
```

在支持 Skill 的环境中，可以直接使用 `$semantic-cinematography`，也可以用自然语言提出场景。默认保留隐式发现。

## 使用示例

```text
请用 semantic-cinematography 设计这个场景的镜头：
雨夜便利店外，她攥着未寄出的辞职信，看见前同事从玻璃后走过却不敲门。
输出主方案、一个备选方案，以及可直接用于视频生成的 prompt_ready。
```

仓库中的 [examples/rainy-convenience-store.json](examples/rainy-convenience-store.json) 展示了严格 JSON 结果，[examples/birthday-toast.md](examples/birthday-toast.md) 展示了简短的人类可读结果。

## 输出原则

Skill 会把“她害怕被拒绝”标成推断，把“她没有敲门”标成事实。每个关键摄影选择都解释它如何服务于戏剧意图。信息不足时，它会列出假设和开放问题，而不是编造人物履历。

默认焦距使用全画幅等效毫米数。需要其他画幅或实际器材时，请在输入中说明。

## 本地验证

需要 Python 3.9 或更高版本：

```bash
python scripts/validate_skill.py .
```

## 许可证

本项目采用 MIT License，见 [LICENSE](LICENSE)。
