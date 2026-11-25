---
name: gpt-image-prompt-writing
description: >-
  Use when the user wants a prompt written, improved, or explained for OpenAI
  image generation (ChatGPT Images or the gpt-image API), including edits, text
  in images, and consistent characters.
---
# GPT 生图提示词写法

调研截至 2026-11-26。型号更新很快，不确定时先查 OpenAI 官方文档。

## 型号（2026-11）
- ChatGPT：ChatGPT Images 2.6。
- API：gpt-image-2.6-flare（快），gpt-image-2.6-sunburst（更细，适合精确编辑和多轮一致）。
- 不要用 chatgpt-image-latest（2026-12-01 关停）、gpt-image-1 或 1.5（已关停）。

## 公式
用途 + 场景 + 主体 + 构图（画幅、景别、机位）+ 光线色彩 + 媒介风格 + 精确文字 + 约束。复杂请求分段写。
- 写实：明确写 photorealistic / real photograph，靠具体的光线、材质和构图；不写“8K”；人像加 no heavy retouching；镜头毫米数只是外观提示。
- 风格化：点名媒介，或说明参考图只提供风格。
- 画面文字：文案放引号里，写清位置、字体和出现几次，再加 no extra text, no watermarks；小字调高画质并人工校对。
- 人物一致：始终带参考图，每轮重复五官和服装约束，写 Do not redesign；多张参考图按编号分工。

## 编辑
`Change only [一件事]. Keep [长相、布局、光线、文字] the same.` 一次只改一件事，把上一张作为下一轮的输入。局部修改可能改到周围，不保证未改区域像素不变，必要时合成回原图。

## ChatGPT 与 API
- ChatGPT：可以多轮对话修改；用选择工具做局部修改时，提示词里也要写清区域；可以上传或 @已保存的参考；画幅用选择器或写进提示词。
- API：参数必须显式设置。quality 有 auto/low/medium/high/xhigh/max；complexity 有 low/medium/high；size 自定义时取 16 的倍数，画幅 1:3 到 3:1；透明背景用 background=transparent 配 png 或 webp，棋盘格不等于透明。不要传 input_fidelity。Responses API 会自动改写提示词，要检查 revised_prompt。

## 模板
```
Create a [photorealistic photograph / 风格] for [用途].
Scene: ...
Subject: [可见外观、姿势、视线]
Composition: [画幅、景别、机位]
Lighting and color: ...
Medium: ...
Text (EXACT): "..."，[位置，只出现一次]
No extra text, no watermarks.
```

## 交付
给可直接复制的英文提示词，附中文意思；写明需要单独设置的画幅和画质；再给一两条“效果不好时怎么改”。
