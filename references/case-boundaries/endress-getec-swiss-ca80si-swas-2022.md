# C3 边界，不挂载、不计覆盖：GETEC PARK.SWISS 能源中心 SWAS 中的 CA80SI（同型号、正向应用，无故障四要素）

- 作者：Endress+Hauser（官方案例研究，未署个人作者；客户引言 Daniel Hartmann, GETEC PARK.SWISS）
- 标题：Water/steam circuit at GETEC PARK.SWISS — SWAS (Steam Water Analytical System) monitors the energy production
- 文档号/版本：Endress+Hauser CA80SI 文档列表所列 GETEC PARK.SWISS SWAS 案例，版本 10/22（2022-10；网页未另标具体日期）
- 原文 URL：https://www.endress.com/en/endress-hauser-group/Case-studies-application-notes/swas-getec
- 摘录日期：2027-01-02
- 来源性质：厂商官方案例研究（`manufacturer_article`）
- 对象：瑞士 Muttenz（Schweizerhalle）GETEC PARK.SWISS AG 的能源中心/垃圾衍生燃料热电能源站；其水/蒸汽回路安装 Endress+Hauser SWAS（Steam Water Analytical System）取样分析面板，测量 pH、电导率、阳离子电导率、硅酸盐和痕量氧；页面“Products and services used”列出 Silica analyzer — Liquiline System CA80SI（同型号）。应用目的为监测锅炉给水、锅炉水、凝结水管线的限值越限，防止腐蚀和沉积。

## 原文摘录

> GETEC PARK.SWISS AG operates a total of 3 energy centers at the Muttenz site (Schweizerhalle), which are used to cover energy requirements.

> By monitoring the steam cycle (boiler feed water, boiler water, condensate lines) for limit violations, the aim is to prevent corrosion and dangerous deposits that could lead to poorer efficiency or even premature shutdown.

> A water/steam analytical system was installed for monitoring. The SWAS (Steam Water Analytical System) is a complete solution pre-assembled on panel. In addition to sample cooling, piping and flow monitoring, pH, conductivity, cation conductivity, silica and trace oxygen are measured.

Products and services used 栏列出：

> Silica analyzer — Liquiline System CA80SI — Colorimetric system for the monitoring of boiler feedwater, steam, condensate and ion exchangers

## 四要素核对

- 具体厂/站/机：有。瑞士 Muttenz（Schweizerhalle）GETEC PARK.SWISS AG 能源中心水/蒸汽回路 SWAS 面板；产品栏明确列出 Liquiline System CA80SI（同型号）。
- 故障现象：无。案例只说明 SWAS 用于监测锅炉给水/锅炉水/凝结水限值越限，防止腐蚀和危险沉积，并列出低停机、较高效率、测量可靠、维护友好等收益；未报告 CA80SI 的任何报警、诊断代码、故障现象或数据异常。
- 检查原因：无。没有针对 CA80SI 的故障检查步骤与原因判定。
- 处置结果：无。没有 CA80SI 维修、换件、清洗、标定纠错或修后验证记录；客户引言讲的是 E+H 本地支持响应快，不是故障处置。

## 为何不能硬挂 / 借用边界

- **同型号但无故障事件**：原文产品栏列出 CA80SI，但案例是 SWAS 系统正向应用介绍；仅有系统级收益和客户对本地服务的总体评价，不能挂接到本线 24 条故障/56 条原因中的任何一条。
- **系统级对象不拆挂**：SWAS 面板的取样冷却、管路、流量监测、pH/电导率/阳离子电导率/痕量氧等属系统集成与其他仪表，不属 CA80SI 本体；不得把 SWAS 或电厂水汽回路问题写成 CA80SI 故障，也不得把其他仪表故障拼入本线。
- **不套数值/不借结论**：文中 12 bar 运行蒸汽、3 座能源中心、超纯水/锅炉给水应用收益等属 GETEC 项目背景或厂商结论，不得写成 CA80SI 故障阈值、量程、维护周期或处置判据。
- **仅作 C3 边界保留**：证明同型号 CA80SI 有公开、可溯源的具名电厂/能源中心 SWAS 正向应用记录，但无故障四要素；不进入任何 fault YAML，不进入 references/cases，不计型号级覆盖。
