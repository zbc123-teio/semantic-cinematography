# 输出 JSON 结构

JSON 是给下游分镜工具或制作表使用的结构化版本。数字字段使用数字类型，未知值使用 `null`，不要用空字符串冒充未知。

```json
{
  "scene_id": "string",
  "reading": {
    "literal_facts": ["string"],
    "implied_subtext": [{"claim": "string", "evidence": "string", "confidence": "high|medium|low"}],
    "uncertainties": ["string"]
  },
  "character_state": [{
    "character": "string",
    "objective": "string",
    "obstacle": "string",
    "public_action": "string",
    "inner_impulse": "string",
    "emotion_intensity": "low|medium|high",
    "baseline_trait": "string",
    "relationship_power": "string",
    "reveal_hide": {"reveal": ["string"], "hide": ["string"]},
    "confidence": "high|medium|low"
  }],
  "environment": {
    "place": "string",
    "time": "string",
    "weather": "string",
    "motivated_sources": ["string"],
    "offscreen_forces": ["string"],
    "information_order": "string"
  },
  "shot_intent": "string",
  "confidence": "high|medium|low",
  "shots": [{
    "shot_id": "string",
    "duration_or_beat": "string",
    "purpose": "string",
    "subject": "string",
    "action": "string",
    "framing": "string",
    "composition": "string",
    "camera_position": "string",
    "angle": "string",
    "lens_mm_full_frame": 50,
    "focus_depth": "string",
    "focus_transition": "string",
    "movement": "string",
    "lighting": {"key": "string", "fill": "string", "rim_or_background": "string", "contrast": "string"},
    "color": "string",
    "sound": "string",
    "transition": "string",
    "rationale": "string",
    "confidence": "high|medium|low"
  }],
  "blocking": ["string"],
  "avoid": ["string"],
  "alternatives": [{"name": "string", "change": "string", "effect": "string", "assumption": "string"}],
  "assumptions": ["string"],
  "open_questions": ["string"],
  "prompt_ready": "string"
}
```

必填的镜头字段是 `shot_id`、`purpose`、`framing`、`lens_mm_full_frame`、`lighting`、`movement`、`rationale` 和 `confidence`。如果用户只要简短答案，可将多个字段合并为自然语言，但不要丢失事实/推断边界。
