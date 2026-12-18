# Contributing

欢迎提交新的分镜映射、示例和错误修复。

## 提交前检查

1. 保持 `SKILL.md` 简洁，把较长的决策表放进 `references/`。
2. 明确区分字面事实、推断和未知信息。
3. 新增 JSON 示例时，保证每个镜头包含 `shot_id`、`purpose`、`framing`、`lens_mm_full_frame`、`lighting`、`movement`、`rationale` 和 `confidence`。
4. 运行 `python scripts/validate_skill.py .`。

不要把某个具体示例中的审美偏好写成所有场景都必须遵守的规则。
