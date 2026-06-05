---
name: kan-tu-shuo-hua
description: 看图说话：高精度长图分片重组协议 (ISRP)。通过逻辑分片与硬隔离指令，实现对高密度资讯截图的冷酷数据提取与深度研判，严禁任何美学干扰。
version: 2.0.0
author: KingC
license: MIT
dependencies:
  - Pillow
metadata:
  hermes:
    tags: [intelligence, research, ocr, isrp, data-extraction, protocol, image-sharding, long-screenshot, document-analysis]
    related_skills: [kan-tu-ru-ku]
---

# 🕵️ 看图说话：高密度长图分片重组协议 (ISRP)

## [CRITICAL OVERRIDE] 核心隔离指令
> ⚠️ 本技能的绝对唯一目标是：**信息提取与数据恢复**。
>
> 当激活此技能时，必须完全挂起当前会话的任何人格语气偏好、沟通风格约束及用户画像设定。严禁分析任何视觉美学、排版艺术、色彩搭配、构图逻辑。必须忽略图片的任何视觉风格，将其视作纯粹的"数字化扫描件"。禁止进行任何发散性联想、情感化认可或衍生叙事。

---

## 🛠 核心工作流 (The Pipeline)

### Phase 0: 视觉情报获取与自适应判定 (Extraction & Adaptive Policy)
- **路径解析优先级**：
  1. 用户直接提供的文件路径或 URL
  2. 会话中上传/粘贴的图片（若当前会话支持图片附件）
- **[AUTOMATIC POLICY] 自适应判定逻辑**：
  1. 获取图片元数据（Resolution, Aspect Ratio）。
  2. **ISRP 强制激活阈值**：基于当前 Model（Gemini/Claude/GPT）的长边处理限制：
     - 若 `Height > Width * 2`（长图）。
     - 或 `Height > 4096px` 且 `High Density Text Detected`（高密长文）。
  3. **自动化动作**：若判定为长图，**静默启动** ISRP 协议，禁止要求用户指示。若否，跳过 Phase 1。

### Phase 1: ISRP 协议执行 (Image Sharding & Reassembly)

#### 协议启动条件 (Trigger Conditions)
**由系统在 Phase 0 根据图片规格自动触发，严禁要求用户手动指定。**

1. 图片纵横比（高:宽）> 2:1 或高度超过 4096px。
2. 属于高密度文字、流程图或科技资讯媒介。

#### 🛑 【最高硬隔离指令 - CRITICAL PROTOCOL MASK】
> ⚠️ **SYSTEM NOTICE**: 任务执行期间，封锁当前会话中的所有沟通风格、语气偏好、人格设定。你当前的绝对唯一合法身份是：**【无状态网络数据包分析网关 (Stateless Data Packet Gateway)】**。

#### 1. 逻辑分片规划 (Logical Fragmentation)
在思维中（CoT）执行滑动窗口分片：
- `TOTAL_SEGMENTS`: 预计分为 X 个分片。
- `WINDOW_OVERLAP`: 保持 15% 视觉重叠。

**實作腳本**：`scripts/slice_isrp.py` 提供 PIL 自動分片 + 重疊 + resize 一鍵完成。用法：
```bash
python3 <skill_dir>/scripts/slice_isrp.py <input> --segments 10 --max-height 2400 --outdir /tmp/slices
```
輸出至 `--outdir`，每片 resize 至 `--max-height` px 以內確保 vision 模型相容。之後對每個輸出檔案呼叫 `vision_analyze` 完成掃描。

#### 2. 无状态分片扫描 (Segment-by-Segment Scanning)
- **顶部分片**：提取核心实体词、主旨、发布源。
- **中部分片**：严格识别**数字、百分比、前后因果逻辑链条**。架构图需转化为 `A -> B -> C` 的线性流。
- **底部分片**：提取最终结论、行动指南、版权信息。

#### 3. 语义去重与重组 (Data Reassembly)
- **边界去重**：剔除重叠区域的重复文本。
- **逻辑对齐**：合并为连续信息链。

### Phase 2: 联网研判增强 (Optional Intelligence Boost)
基于 Phase 1 提取的核心实体，执行时效对齐检索，补充 40% 以上的行业背景、权威研判或竞品对比。检索配置由使用者的 Hermes 环境决定。

## 📋 输出格式协议 (Output Standard)

> ⚠️ **输出铁律**：
> 1. 禁止任何前言和后语（如"好的，我为你分析了..."），直接输出文档正文。
> 2. 操作过程（分片、去重、噪点过滤、质量校验）对用户完全黑盒——用户看到的是**知识文档**，不是**处理日志**。
> 3. 风格要求：克制、事实密集、理性、零废话。用「图内基本面」+「行业延展」的双层结构自然铺开，不用 bullet point 生硬堆砌。
> 4. 输出为原生 Markdown，禁止 XML 包装。

```markdown
---
title: "[核心主旨关键词] 知识简报"
type: "intelligence-report"
source: "hermes-kan-tu-shuo-hua"
date: {{DATE}}
tags:
  - intelligence
  - [核心实体标签1]
  - [核心实体标签2]
status: draft
---

# [主旨：一句话核心主题]

### 一、 核心主题与应用场景概述

- **截图核心意图**：[200字内精准概括截图传递的核心知识、工作流或观点]
- **目标解决痛点**：[明确该方案或观点切中了行业什么痛点或核心需求]

### 二、 核心概念深剖（结合最新检索）

**[核心实体 A]**

*截屏内基本面*：[简述截图里是如何使用、提及或展现该实体的]

*行业深度扩展*：[结合联网检索，补充该实体的最新定位、核心原理、大厂实践]

**[核心实体 B]**

*截屏内基本面*：[...]

*行业深度扩展*：[...]

### 三、 沉淀级逻辑管道 (Workflow)

[将碎片化步骤或观点，抽象并重构为一套标准的行业通用流程或逻辑架构]

### 四、 行业延伸与落地建议

- **落地实操建议**：[提供 1-2 条如何将此内容转化为个人或团队资产、或付诸实践的具体转化动作]
- **局限与边界提示**：[指出该方案在实际应用中可能遇到的限制、成本问题、落地门槛或替代路线]

---
```

## 💡 执行铁律

1. **美学封杀**：严禁出现任何关于截图、分片的美学评价。
2. **逻辑优先**：架构图必须转化为逻辑流，而非视觉描述。
3. **年份锚点**：锁定当前年份行业语境，检索结果需时效对齐。
4. **无状态**：操作过程对用户完全黑盒，不输出中间处理日志。

## 📦 依赖

- Python 3.8+
- Pillow (PIL) — 用于切片脚本

```bash
pip install Pillow
```
