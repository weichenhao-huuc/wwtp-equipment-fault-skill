# 智利 Minera Spence CV-004 尼龙芯输送带过早伸长、打滑起火

- 案例 id：`minera-spence-cv004-belt-stretch-fire-2023`
- 来源：Camila Acuña Guzmán《PROPUESTA PLAN DE MEJORA DE UNA CORREA TRANSPORTADORA CV-004 EN MINERA SPENCE, REGION DE ANTOFAGASTA, CHILE》，Universidad de Atacama 工程学位论文，2023
- 页面时间：2023
- 原文 URL：https://repositorioacademico.uda.cl/bitstream/handle/20.500.12740/16831/bib30008.pdf?sequence=1
- 来源性质：大学机构库公开发布的工程学位论文（非期刊）
- 来源级别：L2 公开案例，**跨行业、跨品牌、跨带型，弱旁证；不计型号级覆盖**
- 抓取日期：2026-12-29
- 适用设备边界：智利 Minera Spence CV-004 长距离输送带（提升高度 26.9 m、设计/运行约 6,919 t/h、Nylon-Nylon 芯带；论文建议改 ST1600 钢丝绳芯），不是 Martin Sprocket & Gear CEMA 带式输送机；仅作“尼龙芯带伸长率大/选型不足→过早伸长→配重行程耗尽/打滑”的机理旁证，不套带强、运量、伸长率等数值。

## 1. 设备与场景
- 智利 Minera Spence 矿区 CV-004 输送带，提升高度 26.9 m，名义能力约 6,919 t/h（论文计算工况），原设计为 Nylon-Nylon 芯带；2023-01-25 大修中更换为同规格 Nylon-Nylon 新带。
- 输送机采用重锤/配重张紧，带罩壳封闭，设有打滑/零速保护；论文同时审查控制、保护响应和驱动启停逻辑。

## 2. 故障现象
- 2023-02-18 CV-004 运行中发生严重故障：胶带起火并断带，停产约 90.8 h；之前在 2022-10-07、2023-01-25、2023-02-09 已有配重触地/伸长/换带等事件记录。
- 起火前，输送机先以 pony 低速启动 10 min，随后主电机运行约 2 min，胶带未实际移动，带与驱动滚筒持续打滑摩擦。

## 3. 检查/原因
- 论文将本次事故的诱因描述为：胶带过早伸长，运行到配重触地，导致胶带与驱动滚筒之间打滑，摩擦升温至胶带着火；此前同类故障至少发生 3 次。
- 论文另一节“第四假设”验证：保护设定为打滑/零速 10–15 s 动作，但现场保护响应迟滞，主电机在胶带不动情况下继续运行约 2 min，摩擦升温起火；该点列为已证实的直接原因。
- 论文在原因表同时注明“配重触地”这一条“未能现场核实，但需分析”，故原文对单一因果链存在内部保留；作者建议改用 ST1600 钢绳芯带，计算伸长率比 Nylon-Nylon 低约 1.9%。

## 4. 处置与结果
- 2023-01-25 已更换同规格 Nylon-Nylon 带，但 2023-02-18 仍发生起火；论文提出改用 ST1600 钢丝绳芯带（钢绳直径 ≤6.2 mm 以匹配现有滚筒最小直径）并完善打滑/零速保护与操作规程。
- 论文为改进方案与计算论证，未报告改带后运行寿命或改造后验证数据。

## 5. 与手册的对应与不套用
- 可旁证机理：Nylon-Nylon 芯带刚度/伸长特性不适应该长距离、大提升、高运量工况，运行中伸长量过大，耗尽配重行程并降低张力，对应 `excessive-stretch` 的“皮带规格不足或欠带强”（`72-r8-c10`）。只作 B 级低置信机理旁证。
- 不套用：原文为智利矿山长距离带机，不是 Martin CEMA 散料带机；不套 26.9 m、6,919 t/h、ST1600、1.9%、6.2 mm、90.8 h 等数值；原文自身对“配重触地”表示未能核实、并将保护响应迟滞列为直接原因，不得写成“伸长单一原因确定导致火灾”，不计型号级覆盖。

## 6. 原文关键句
- “En relación con la correa transportadora CV-004 se produjo una falla de gran magnitud, debido una elongación prematura, culminando en un incendio y corte de la cinta, cuyas causas fueron analizadas en el marco de este proyecto.”
- “El origen de esta falla se debe a la elongación de la correa, llegando al punto de operar con el contrapeso a piso, lo cual ocasionó que se generara deslizamiento entre correa-polea motriz, elevando la temperatura debido a la fricción, hasta el punto de inflamación de la correa transportadora.”
- “La correa que se cambió era de las mismas características que la anterior (Nylon-Nylon)”
- “Este punto no se pudo verificar, pero es una causa que se debe analizar”
- “el porcentaje de elongación va a ser un 1,9 % menor al de la cinta nylon nylon, cumpliendo con el objetivo del plan de mejora.”
