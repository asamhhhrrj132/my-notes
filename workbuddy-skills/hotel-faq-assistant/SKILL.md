---
name: "hotel-faq-assistant"
display_name: "酒店民宿客服问答助手"
display_name_en: "Hotel & BnB FAQ Assistant"
description: "为酒店、民宿、客栈搭建一套可直接使用的客服问答知识库和回复话术。当用户说帮我做酒店客服、民宿客服话术、客人常问的问题怎么回、做一份客服 FAQ 时使用。"
description_zh: "为酒店、民宿、客栈整理一份可编辑的常见问题知识库，配上标准回复话术和一套自查工具，让前台或 AI 客服按规矩回答入住、退改、早餐、停车等问题，不确定的就转人工。"
description_en: "Build an editable FAQ knowledge base with standard replies and a checker for hotels and homestays: check-in, cancellation, breakfast, parking and more, always escalating what it cannot answer."
examples_zh: ["帮我给民宿做一份客服问答库", "客人总问停车和早餐，帮我整理一套标准回复", "给酒店前台做一套客服话术"]
examples_en: ["Build a FAQ knowledge base for my homestay", "Make standard replies for guest questions about parking and breakfast", "Create a front-desk script for a small hotel"]
version: "1.0.0"
author: "宁子 · 工具收纳师"
---

# 酒店民宿客服问答助手

帮酒店、民宿、客栈搭一套「客人常问问题 → 标准回复」的知识库，并生成一份给 AI 客服用的回复规矩，最后用脚本自查有没有漏答、答得含糊。

## 适用场景

- 用户开酒店、民宿、客栈，想把前台重复回答的问题固化下来。
- 用户想把常见问题交给 AI 客服，但怕它乱说，需要一套「只按这份资料回答」的规矩。
- 用户想改造自己的 FAQ，让它更完整、更好用。

## 前置条件

- 无需安装任何东西，脚本只用 Python 3 标准库。
- 需要用户提供店铺的真实信息；用户一时给不全，先用模板占位，并明确标出「待补充」。

## 执行步骤

1. **收集信息**（一次只问一类，尽量不要一次抛一堆问题；用户不想答就先用模板默认值并标注「待补充」）：
   - 店名、类型（酒店/民宿/客栈）、所在城市与大致位置
   - 入住和退房时间、是否支持提前入住/延迟退房
   - 房型与价格区间（可只给区间）
   - 早餐、停车、宠物、加床、儿童政策
   - 退改规则、押金、发票、押金退还
   - 周边交通、景区、餐饮
   - 特殊规则（如禁烟、入住人数上限、夜间安静时间）
2. **复制模板**：把 `@references/faq-template.md` 复制成工作目录下的 `FAQ.md`，按用户信息逐项填写。用户没提供的条目标「待补充」。
3. **生成客服规矩**：照 `@references/reply-rules.md` 生成 `客服规矩.md`，核心要求是：只根据 `FAQ.md` 回答；查不到就说「我帮您确认一下」；不承诺退款、价格、房态。
4. **自查**：运行：

```bash
python scripts/faq_lint.py FAQ.md
```

   - 会列出空答案、过短答案、含未填占位（如「待补充」「XXX」）、重复问题。
   - 按提示补完后，再跑一遍确认通过。
5. **交付并汇报**：告诉用户生成了哪几个文件、哪些条目还需要补充、怎么把这个知识库交给 AI 客服使用。

## 输出格式

- `FAQ.md`：按「入住/退房、价格与房型、早餐与设施、退改与发票、交通周边、特殊规则」分区，每条问题配标准回复。
- `客服规矩.md`：可直接粘贴给 AI 客服的指令模板。
- 自查结果：通过/待补充项清单。

## 异常处理

- 用户只给了一部分信息：照常生成，未提供的标「待补充」，不编造价格、政策。
- 用户要把价格写得很具体：提醒「价格若会变动，建议写价格区间或注明以预订页面为准」。
- 用户想做「全国通用旅游客服」：说明本技能定位是单一门店的专属客服，不适用范围过宽的场景。

## 边界

- 不替用户去任何平台改房态、调价、处理退款，只产出可用的文档。
- 不编造不存在的设施或政策；不确定的一律标「待补充」。
