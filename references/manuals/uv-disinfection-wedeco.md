# WEDECO Spektron 系列 UV 消毒装置安装与操作手册摘录（德语原版）

- 文档：`Einbau- und Betriebsanleitung WEDECO UV-Anlagen Spektron-Baureihe — EcoTouch — Vario- und Wischeroption`（封面另标 `Übersetzung der Originalbetriebsanleitung`）
- 原厂/品牌：Xylem Water Solutions Herford GmbH（WEDECO，威德高）；地址 Boschstraße 4–14, 32051 Herford, Deutschland
- 文档信息：文件 `Manual_Spektron Baureihe_ger_12.07.2019`；版本 `12.07.2019`；日期 `15.07.2019`；德语；PDF 共 154 页；© Xylem Water Solutions Herford GmbH 2019
- PDF URL（第三方经销商 nanovita 网站公开托管的原厂手册全文）：https://www.nanovita.de/pdfs/Manual_Spektron%20Baureihe_ger_12.07.2019.pdf
- 摘录日期：2026-12-30
- 来源性质：手册正文、版权页、版次与文件名为 Xylem/WEDECO 原厂文档，但本次实际可下载 URL 为第三方经销商服务器，非 xylem.com 官方域名；建议主审在 provenance 按 `third_party_copy` 保守登记（若复核到 Xylem 官方直链再改 `official_pdf`）。
- 说明：本文件只摘录项目引用条文与第 12.7 节报警/故障表，非全文；德语 quote 为原文，中文为项目翻译，不是官方中文版。`validate.py` 校验 quote 以本文件德语原文为准，去空白后子串匹配。
- 覆盖边界：只收 WEDECO Spektron 系列闭式管道 UV 反应器（手册示例列出的 Spektron 2e、5e、10e、15e–50e、75e、90e–4000e、6000e；EVG 章节另提及 160e、260e 及 2000 以上机型；带 EcoTouch 控制器，可选 Vario 与 Wisch 选项，自动擦拭系统仅 Spektron 30e 及以上可选）。不覆盖 TAK、Duron、Aquada、LBX、Quadron、K143 等 Wedeco 其他系列，不覆盖 TrojanUV 或其他品牌，不覆盖明渠式 UV、臭氧/次氯酸钠/二氧化氯发生器、加氯机、加药装置、膜组件或过滤器。
- 适用介质边界：手册第 4 章明确 `Die Wedeco UV Desinfektions-Anlage ist ausgelegt für die Desinfektion von Trinkwasser durch die physikalische Wirkung von ultraviolettem Licht.` 及 `Die Anlage darf nur betrieben werden, wenn der UV-Reaktor komplett mit Wasser gefüllt ist.`；本线按饮用水/高透光率工艺水闭式管道 UV 处理，不外推至污水明渠 UV 或低 UVT 废水。

## 1. 用途、结构与关键参数原文

### 1.1 用途与安全前提（第 17 页）

> Die Wedeco UV Desinfektions-Anlage ist ausgelegt für die Desinfektion von Trinkwasser durch die physikalische Wirkung von ultraviolettem Licht.

> Die Anlage darf nur betrieben werden, wenn der UV-Reaktor komplett mit Wasser gefüllt ist.

> Benutzen Sie die UV-Strahler niemals außerhalb der UV-Anlage!

> Benutzen Sie die UV-Strahler niemals zur Raumbeleuchtung oder Ähnlichem!

### 1.2 结构组成（第 18–29 页）

- 第 5 章：`Die Hauptkomponenten der UV-Anlage sind der UV-Reaktor und der Schaltschrank.`；`Optional sind die Spektron e-Geräte mit einem automatischen Wischsystem ausgestattet`；`Diese Option steht nur für die Geräte ab Spektron 30e zur Verfügung.`
- UV 反应器典型组成（第 19 页表）：不锈钢反应器壳体（`Reaktorgehäuse`）、可选擦拭箱 `Wischerbox`（含擦拭电机、擦拭控制板、手动开关、急停按钮）、带石英套管与 UV 灯管的灯管接头（`Strahleranschluss inkl. Quarzrohr und UV-Strahler`）、UV 传感器（`UV-Sensor`，连续测量对应 UV 灯管强度）、顶部手动排气球阀（`Entlüftungsventil`）、底部手动排空球阀（`Entleerungsventil`）。
- 控制柜（`Schaltschrank`）含 EcoTouch 控制器、电子镇流器 EVG、机柜风扇/过滤垫/可选空调（`Klimagerät`）及上下游接线端子等；本手册按不同功率段分列 EVG（2e/5e/10e；15 及以上；160e/260e 及 2000 以上）。
- 传感器与安全元件：UV 强度传感器、可选 UVT 测量仪（信号 4–20 mA）、温度传感器（可选）、流量计信号、反应器温度开关（第 20 页：`Temperatur- schalter Sicherheitsvorrichtung zur Kontrolle der Wassertemperatur im UV-Reaktor`）；柜内温度开关用于柜内过温报警（见 12.7 `Alarm: Übert. Schrank`）。本手册未给出明渠液位计/溢流堰/闸门等明渠 UV 部件。

### 1.3 明确数值与维护周期（第 12.7、13.1、13.2 页）

- 柜内过温报警描述明确：`Die Umgebungstemperatur im Schaltschrank ist auf über 50°C angestiegen.`
- UV 强度低报警/警告处置中明确：`Bei mehr als 14.000 Betriebsstunden UV-Strahler austauschen`。
- 擦拭环与传感器刷更换：`alle 30.000 Wischzyklen`（第 114 页）。
- UV 传感器更换/校准周期：`Mind. alle 15 Monate`（第 114 页）；认证系统复校：`10.000` 运行小时 / `alle 2 Jahre`（第 117 页）。
- 模拟量信号故障判定：`(>20,5mA oder < 3,5mA*)` 且 `*nur 4-20 mA`（第 98、109、110 页）。
- 流量过低报警延时明确为 `4 min`（第 99 页）。
- 存储环境（第 36 页）：`+5 bis 40°C sowie einer Luftfeuchtigkeit < 75%`；`Vermeiden Sie auf alle Fälle das Einfrieren der UV-Anlage.`
- 注意：手册第 8 章 `Technische Daten` 只写 `Beachten Sie das entsprechende Datenblatt im Anhang.`，第 154 页“技术数据表”在可抽取文本中为空白/图片页，未能核到各型号流量、UVT、UVI、压力、功率等铭牌级阈值；正文把 UV 强度/剂量/流量报警限值交由具体机型与 EcoTouch 参数（Desinfektionsmethode、Design-Durchfluss、Grenzen-Display）设定，本摘录不编造通用型号阈值，不把其他型号/品牌数值补入。

### 1.4 安全门与检修原文（第 9–16、113 页）

> Jede Person, die mit der Installation, Inbetriebnahme, Bedienung und Wartung der UV-Anlage und den dazugehörigen Komponenten beauftragt ist, muss diese Anleitung und besonders das Kapitel „Sicherheit“ gelesen und verstanden haben.

> Die Installation, Inbetriebnahme, Bedienung und Wartung der UV-Anlage darf nur von autorisiertem und unterwiesenem Fachpersonal durchgeführt werden.

> Schalten Sie die UV-Anlage spannungsfrei und sichern Sie die Anlage gegen unbefugtes Einschalten.

> Warten Sie 10 Minuten nach Ausschalten der UV-Anlage, bevor Sie die UV-Strahler wechseln.

> Vor jeglicher Arbeit am UV-Reaktor den Reaktor druckentlasten! Ventile vorsichtig öffnen, um den Druck im UV-Reaktor herabzusetzen.

> Schalten Sie UV-Strahler niemals außerhalb des UV-Reaktors ein.

> Bei der Funktionskontrolle oder Fehlersuche kann es erforderlich sein, dass ein eingeschalteter UV-Strahler nicht völlig gekapselt ist. Schutz der Haut und insbesondere der Augen ist dann zwingend erforderlich.

> Die Niederdruck-Hochleistungs-UV-Strahler enthalten eine geringe Menge an Amalgam mit gebundenem Quecksilber.

> Wenn ein Strahler im Quarzhüllrohr bricht, muss auch das Quarzhüllrohr ausgetauscht und entsprechend den lokalen Entsorgungsvorschriften entsorgt werden.

> Schließen Sie sofort das stromabwärts gelegene Absperrventil.

> Schließen Sie die Zu- und Ablaufarmaturen und sichern Sie sie gegen unbefugtes Bedienen.

- 项目施工安全门：A/B 阶段的安全条除引 CJJ 60-2011 3.1.6 与 3.2.5 外，应保留本手册的断电挂牌/防误合闸、反应器泄压、灯管停机后冷却 10 min、严禁裸眼/裸肤接触 UV、灯管/石英管破损时关闭下游阀并按含汞/玻璃废物处置等现场安全门；不得用“正常运行 UV 完全屏蔽”弱化检修时的 UV 防护。

## 2. 第 12.7 节 Warn- und Alarmmeldungen 总则（第 94 页）

- 位置：第 12 章 `Betrieb`，12.7 `Warn- und Alarmmeldungen`，印刷页 94–111（PDF 第 94–111 页；第 112 页为空白/续表页）。
- 表头六列：`Meldung` / `Priorität` / `Zeitverzögerung` / `Beschreibung` / `Aktion durch UV Anlage` / `Aktion durch Bediener`。原文无行号；本摘录按 12.7 表内顺序编号 `12.7-r1`–`12.7-r24`，`12.7-rN` 为项目编号，不是原厂编号。
- 优先级定义原文（第 94 页）：

> Warnung (Niedrige Priorität) – Eine Warnmeldung hat einen geringen Einfluss auf den UV-Desinfektions-Prozess und/oder auf die Anlage selbst, bedarf jedoch sofortiger Aufmerksamkeit. Die Ursache der Warnung muss sobald wie möglich behoben werden.

> Alarm (Hohe Priorität) – Eine Alarmmeldung hat einen hohen Einfluss auf den UV-Desinfektions-Prozess und/oder die Anlage selbst. Sofortiges Handeln ist zwingend notwendig.

- 关联报警提示（第 94 页）：`Beim Auftreten einer Warnung oder eines Alarms können daraus weitere Warnungen und Alarme resultieren.`
- 状态栏/事件列表（第 93–94 页）：`Warnung` / `Alarm` 显示于每屏底部状态区，事件列表 `Ereignis-Liste` 给出具体报警名称；`Abschalten` 表示 `Die UV-Anlage schaltet wegen einer Störung (Alarmmeldung) ab.`；`Warnung` 表示预报警；`Alarm` 表示报警。

### 2.1 报警/故障信息总表（24 条）

| 序 | Meldung（德语原文） | 项目译文 | 优先级 | 延时 | 页码 | cause_key |
|---|---|---|---|---|---|---|
| 1 | `Warnung: Kühlg. (wenn vorhanden)` | 警告：制冷/空调装置（如配置） | 低 | 无 | p95 | 12.7-r1 |
| 2 | `Alarm: Übert. Schrank (optional)` | 报警：控制柜过温（可选） | 高 | 是（经时间显示/“Übertemp.”延时） | p95 | 12.7-r2 |
| 3 | `Alarm: Übertemperatur EVG` | 报警：EVG 镇流器过温 | 高 | 是（经时间显示/“Übertemp.”延时） | p96 | 12.7-r3 |
| 4 | `Alarm: Übertemperatur Reaktor` | 报警：反应器过温 | 高 | 是（经时间显示/“Übertemp.”延时） | p97 | 12.7-r4 |
| 5 | `Warnung: Signalfehler Temperat. (Option)` | 警告：温度信号故障（可选） | 低 | 无 | p98 | 12.7-r5 |
| 6 | `Warnung:: Signalfehler Leistung (Option)` | 警告：功率信号故障（可选） | 低 | 无 | p98 | 12.7-r6 |
| 7 | `Alarm: Durchfl. zu ger.` | 报警：流量过低 | 高 | 4 min | p99 | 12.7-r7 |
| 8 | `Warnung: Design-Durchfl. zu hoch` | 警告：超过设计流量 | 低 | 无 | p99 | 12.7-r8 |
| 9 | `Alarm: Durchfl. zu hoch` | 报警：流量过高 | 高 | 无 | p100 | 12.7-r9 |
| 10 | `Alarm: Fehler Strahler` | 报警：UV 灯管故障 | 高 | 无 | p101 | 12.7-r10 |
| 11 | `Alarm: UV zu gering` | 报警：UV 强度/剂量过低 | 高 | 无 | p102 | 12.7-r11 |
| 12 | `Warnung: UV zu gering` | 警告：UV 强度/剂量过低 | 低 | 无 | p103 | 12.7-r12 |
| 13 | `Alarm: UVT zu gering` | 报警：UVT 过低 | 高 | 无 | p104 | 12.7-r13 |
| 14 | `Warnung: UVT zu gering` | 警告：UVT 过低 | 低 | 无 | p105 | 12.7-r14 |
| 15 | `Warnung: Disinf. Out of Spec. (verfügbar bei UVDGM)` | 警告：消毒不达标（仅 UVDGM） | 低 | 无 | p105 | 12.7-r15 |
| 16 | `Warnung: Strhl.-Nutzungsdauer abgelaufen` | 警告：UV 灯管使用寿命到期 | 低 | 未列（“-”） | p106 | 12.7-r16 |
| 17 | `Warnung: Wischerring-Nutzungsdauer abgelaufen` | 警告：擦拭环使用寿命到期 | 低 | 未列 | p106 | 12.7-r17 |
| 18 | `Warnung: Wischerfehler (wenn vorhanden)` | 警告：擦拭系统故障（如配置） | 低 | 无 | p106 | 12.7-r18 |
| 19 | `Alarm: Komm. Fehler EA-Board` | 报警：EA 板通信故障 | 高 | 无 | p107 | 12.7-r19 |
| 20 | `Alarm: Komm. Fehler Rack` | 报警：机架通信故障 | 高 | 无 | p107 | 12.7-r20 |
| 21 | `Alarm: Komm. Fehler EVG` | 报警：EVG 通信故障 | 高 | 无 | p108 | 12.7-r21 |
| 22 | `Alarm: Durchfl. Signalfehler` | 报警：流量信号故障 | 高 | 无 | p109 | 12.7-r22 |
| 23 | `Alarm: UVT Signalfehler` | 报警：UVT 信号故障 | 高 | 无 | p110 | 12.7-r23 |
| 24 | `Warnung: UV wird angepasst` | 警告：UV 正在调整 | 低 | 未列 | p111 | 12.7-r24 |

### 2.2 逐条描述、可能原因与处置清单（原文 + 项目翻译）

#### 12.7-r1 `Warnung: Kühlg. (wenn vorhanden)`（p95）

- 优先级/延时：低/无；`Aktion durch UV Anlage`：`- Warnmeldung - Die Warnmeldung wird automatisch zurückgesetzt, wenn die Ursache der Störung behoben ist.`
- 描述：`Das Klimagerät arbeitet nicht korrekt.` → 空调/制冷装置工作不正常。
- 可能原因：该行未单列 `Mögliche Ursachen`，仅描述“Klimagerät arbeitet nicht korrekt”。
- 处置：`Klimagerät überprüfen` → 检查空调/制冷装置。

#### 12.7-r2 `Alarm: Übert. Schrank (optional)`（p95）

- 优先级/延时：高/是（经时间显示 `Zeit` 的 `Übertemp.` 延时）；`Aktion durch UV Anlage`：`- Die UV-Strahler schalten nach Ablauf der Übertemperatur-Zeitverzögerung ab.`；`Ist Freigabe Durchfluss = Ja, wird das Relais Freigabe-Durchfluss deaktiviert während die UV-Ausschaltverzögerung läuft. Nach Ablauf der UV-Ausschaltverzögerung schalten die Strahler aus.`
- 描述：`Der Schaltschrank-Temperaturschalter hat ausgelöst. Die Umgebungstemperatur im Schaltschrank ist auf über 50°C angestiegen.` → 控制柜温度开关已动作，柜内环境温度升至 50°C 以上。
- 可能原因：`EVG-Lüfter nicht in Betrieb`（EVG 风扇未运行）；`Verschmutzte / blockierte Filter`（过滤器脏污/堵塞）；`Klimagerät ist ausgefallen (wenn vorhanden)`（空调故障，如配置）。
- 处置：`EVG-Lüfter überprüfen`；`Filter überprüfen und reinigen`；`Lüfter-Sicherungen überprüfen`；`Klimagerät überprüfen, falls vorhanden`；`Wenn zutreffend, -Neustart drücken oder -Fern-Start-Signal aktivieren`。

#### 12.7-r3 `Alarm: Übertemperatur EVG`（p96）

- 优先级/延时：高/是（经时间显示 `Zeit` 的 `Übertemp.` 延时）；系统动作同 12.7-r2：`Die UV-Strahler schalten nach Ablauf der Übertemperatur-Zeitverzögerung ab.`；`Freigabe Durchfluss` 在 UV 关机延时期间失电，延时结束后灯管熄灭。
- 描述：`EVG Platine hat eine Übertemperatur festgestellt` → EVG 板检测到过温。
- 可能原因：`EVG-Lüfter nicht in Betrieb`；`Verschmutzte / blockierte Filter`；`Klimagerät ist ausgefallen (wenn vorhanden)`。
- 处置：`EVG-Lüfter überprüfen`；`Filter überprüfen und reinigen`；`Lüfter-Sicherungen überprüfen`；`Klimagerät überprüfen, falls vorhanden`；`Wenn zutreffend, -Neustart drücken oder -Fern-Start-Signal aktivieren`。

#### 12.7-r4 `Alarm: Übertemperatur Reaktor`（p97）

- 优先级/延时：高/是（经时间显示 `Zeit` 的 `Übertemp.` 延时）；系统动作：`- Die UV-Strahler schalten nach Ablauf der Übertemperatur-Zeitverzögerung ab.`；`- Der Ausgang Intervall-Spülung wird aktiviert, um den Reaktor zu kühlen.`；`Ist Freigabe Durchfluss = Ja, wird das Relais Freigabe-Durchfluss deaktiviert während die UV-Ausschaltverzögerung läuft.`
- 描述：`Die Temperatur im Reaktor ist zu hoch.` → 反应器内温度过高。
- 可能原因：`Die Durchflussrate ist zu gering`（流量过小）；`Es ist nicht genug Wasser im Reaktor`（反应器内水量不足）。
- 处置：`Durchflussrate erhöhen`；`Sicherstellen, dass Wasser im Reaktor ist`；`Wenn zutreffend, -Neustart drücken oder -Fern-Start-Signal aktivieren`。

#### 12.7-r5 `Warnung: Signalfehler Temperat. (Option)`（p98）

- 优先级/延时：低/无；系统动作：`Warnmeldung`；`Die Warnmeldung wird automatisch zurückgesetzt, wenn die Ursache der Störung behoben ist.`
- 描述：`Strom ist außerhalb des Bereichs (>20,5mA oder < 3,5mA*)`；原文脚注 `*nur 4-20mA` → 电流超出 4–20 mA 范围（>20.5 mA 或 <3.5 mA）。
- 可能原因：`Kabel defekt`；`Temperaturfühler nicht / nicht korrekt angeschlossen`；`SPS-Kommunikation gestört`。
- 处置：`Kabel und Verbindungen prüfen`；`Temperaturfühler und Signalkalibrierung prüfen`；`Wenn vorhanden, - Buskommunikation prüfen Link Status muss AKTIV sein`；参阅 `Network-Display` 章节。

#### 12.7-r6 `Warnung:: Signalfehler Leistung (Option)`（p98）

- 优先级/延时：低/无；系统动作同 12.7-r5：`Warnmeldung`；`Die Warnmeldung wird automatisch zurückgesetzt, wenn die Ursache der Störung behoben ist.`
- 描述：`Strom ist außerhalb des Bereichs (>20,5mA oder < 3,5mA*)`；`*nur 4-20mA` → 功率信号电流超出 4–20 mA 范围。
- 可能原因：`Kabel defekt`；`Leistungsmesser nicht / nicht korrekt angeschlossen`；`SPS-Kommunikation gestört`。
- 处置：`Kabel und Verbindungen prüfen`；`Leistungsmesser prüfen`；`Wenn vorhanden, - Buskommunikation prüfen Link Status muss AKTIV sein`。

#### 12.7-r7 `Alarm: Durchfl. zu ger.`（p99）

- 优先级/延时：高/4 min；系统动作：`Alarmmeldung`；按 `Freigabe Durchfluss` 与 `Stopp bei Alarm` 配置：`Ist Freigabe Durchflusses = Ja, wird das Relais Freigabe Durchfluss deaktiviert.`；`Ist Stopp bei Alarm = Ja, schalten die Strahler aus.`
- 描述：`Die Durchflussrate liegt unter dem Alarmgrenzwert. Dies kann zu Überhitzung der UV-Strahler führen.` → 流量低于报警限值，可能导致 UV 灯管过热。
- 可能原因：该行未单列 `Mögliche Ursachen`（由流量低于报警限值直接触发）。
- 处置：`Durchflussrate erhöhen`；`Wenn zutreffend, -Neustart drücken oder -Fern-Start-Signal aktivieren`。

#### 12.7-r8 `Warnung: Design-Durchfl. zu hoch`（p99）

- 优先级/延时：低/无；系统动作：`Warnmeldung`；`Die Strahlerleistung wird erhöht.`；`Die EcoTouch setzt die Warnung zurück, wenn der Durchfluss unter der maximalen Design-Grenze liegt.`
- 描述：`- Die Durchflussrate liegt über dem Auslegungs-Grenzwert`；`- Die Durchflussrate entspricht nicht den Anforderungen` → 流量超过设计限值/不符合要求。
- 可能原因：该行未单列 `Mögliche Ursachen`（由设计流量超限/流量不符合要求直接触发）。
- 处置：`Durchfluss reduzieren`；`Durchflussmesser / Signal-kalibrierung überprüfen`；`Im Anlagen-Status-Display den Design-Durchfluss überprüfen`。

#### 12.7-r9 `Alarm: Durchfl. zu hoch`（p100）

- 优先级/延时：高/无；系统动作：`Alarmmeldung.`；`Bei UVDGM: Off Specification-Signal`；`Die Strahlerleistung wird auf 100% erhöht.`；`Ist Freigabe Durchflusses = Ja, wird das Relais Freigabe Durchfluss deaktiviert.`；`Ist Stopp bei Alarm = Ja, schalten die Strahler aus.`
- 描述：`- Die Durchflussrate liegt über dem Alarmgrenzwert.`；`ACHTUNG! Eine ausreichende Desinfektion ist nicht mehr gewährleistet.`；`Die eingestellte Desinfektionsmethode definiert den Grenzwert für den Durchfluss, beachten Sie Kapitel Anlagen-Display: Parameter Design Durchfluss.` → 流量高于报警限值，不能保证充分消毒；报警限值由消毒方法/设计流量参数定义。
- 可能原因：该行未单列 `Mögliche Ursachen`（由流量高于报警限值直接触发）。
- 处置：`Durchfluss reduzieren`；`Durchflussmesser / Signal-kalibrierung überprüfen`；`Im Anlagen-Status-Display den Design-Durchfluss überprüfen`；`Das "Off Specification"-Wasser ordnungsgemäß entsorgen`；`Wenn zutreffend, -Neustart drücken oder -Fern-Start-Signal aktivieren`。

#### 12.7-r10 `Alarm: Fehler Strahler`（p101）

- 优先级/延时：高/无；系统动作：`Alarmmeldung`；`Bei UVDGM: Off Specification-Signal`；`Bezüglich Strahler- und Durchflussverhalten beachten, Sie die Kapitel Freigabe Durchfluss und Stopp bei Alarm.`；`Die Strahlerleistung wird auf 100% erhöht.`；`Ist Freigabe Durchflusses = Ja, wird das Relais Freigabe Durchfluss deaktiviert.`；`Ist Stopp bei Alarm = Ja, schalten die Strahler aus.`
- 描述：`Mindestens ein Strahler ist ausgefallen.` → 至少一支 UV 灯管故障/熄灭。
- 可能原因：`Strahler defekt`（灯管损坏）；`EVG-Platine defekt`（EVG 板损坏）。
- 处置：`EVG-Platine überprüfen und ggf. austauschen`；`UV-Strahler überprüfen und ggf. austauschen`；`Das "Off Specification"-Wasser ordnungsgemäß entsorgen`；`Wenn zutreffend, - Neustart drücken oder -Fern-Start-Signal aktivieren`。

#### 12.7-r11 `Alarm: UV zu gering`（p102）

- 优先级/延时：高/无；系统动作：`Alarmmeldung`；`Bei UVDGM: Off Specification-Signal`；`Bezüglich Strahler- und Durchflussverhalten beachten, Sie die Kapitel Freigabe Durchfluss und Stopp bei Alarm.`；`Die Alarmmeldung wird automatisch zurückgesetzt, wenn die Ursache der Störung behoben ist.`；`Die Strahlerleistung wird auf 100% erhöht.`；`Ist Freigabe Durchflusses = Ja, wird das Relais Freigabe Durchfluss deaktiviert.`；`Ist Stopp bei Alarm = Ja, schalten die Strahler aus.`
- 描述：`Für DVGW und ÖNorm: Die UV-Intensität liegt unter dem Alarmgrenzwert.`；`Für PSS, NWRI und UVDGM: Die UV-Dosis ist geringer als die Mindest-Design-Dosis oder die aktuelle Desinfektionsleistung liegt unterhalb des Desinfektionsziels` → DVGW/ÖNORM 下 UV 强度低于报警限值；PSS/NWRI/UVDGM 下 UV 剂量低于最小设计剂量或当前消毒能力低于消毒目标。
- 可能原因：`Die UV-Strahler erreichen das Ende der Nutzungsdauer.`；`Ein oder mehrere UV-Strahler sind ausgefallen`；`Die Wischerringe sind abgenutzt`；`Die Quarzrohre sind verschmutzt`；`Die UV-Transmission entspricht nicht den Anforderungen`；`Die Durchflussrate entspricht nicht den Anforderungen`。
- 处置：`Betriebsstunden der UV-Strahler überprüfen`；`Ein-/Ausschaltungen der UV-Strahler überprüfen`；`Bei mehr als 14.000 Betriebsstunden UV-Strahler austauschen`；`Ggf. defekte Strahler austauschen`；`UV-Sensor reinigen`；`Quarzrohre reinigen`；`Ggf. Wischerringe austauschen`；`Das "Off Specification"-Wasser ordnungsgemäß entsorgen`；`Wenn zutreffend, -Neustart drücken oder -Fern-Start-Signal aktivieren`。

#### 12.7-r12 `Warnung: UV zu gering`（p103）

- 优先级/延时：低/无；系统动作：`Warnmeldung`；`Die Warnmeldung wird automatisch zurückgesetzt, wenn der Grenzwert nicht mehr unterschritten wird.`；`Reaktor erfüllt die Spezifikationen`；`Die Strahlerleistung wird erhöht, um den Zielwert einzuhalten.`；`Liegt die Strahlerleistung für die Alarmverzögerungszeit bei 100%: Wird Warnung UV zu gering ausgelöst.`；`Die EcoTouch setzt die Warnung zurück, wenn RED/logi größer ist als der untere Grenzwert.`
- 描述：`Für DVGW und ÖNorm: Die UV-Intensität liegt unter dem Warngrenzwert.`；`Für PSS, NWRI und UVDGM: Die UV-Dosis ist geringer als die Mindest-Design-Dosis + die Hälfte der Offset-Dosis.`；`Die aktuelle Desinfektionsleistung liegt unter dem Warnwert und über dem Desinfektionsziel.` → UV 强度/剂量低于警告限值但仍高于消毒目标（或处于警告带）。
- 可能原因：`Die UV-Strahler erreichen das Ende der Nutzungsdauer`；`Die Quarzrohre sind verschmutzt`；`Die Wischerringe sind abgenutzt`；`Die UV-Transmission entspricht nicht den Anforderungen`。
- 处置：`Betriebsstunden der UV-Strahler überprüfen`；`Ein-/Ausschaltungen der UV-Strahler überprüfen`；`Bei mehr als 14.000 Betriebsstunden UV-Strahler austauschen`；`Ggf. defekte Strahler austauschen`；`UV-Sensor reinigen`；`Quarzrohre reinigen`；`Ggf. Wischerringe austauschen`。

#### 12.7-r13 `Alarm: UVT zu gering`（p104）

- 优先级/延时：高/无；系统动作：`Alarmmeldung`；`Bei UVDGM: Off Specification-Signal`；`Bezüglich Strahler- und Durchflussverhalten beachten, Sie die Kapitel Freigabe Durchfluss und Stopp bei Alarm.`；`Die Strahlerleistung wird auf 100% erhöht.`；`Ist Freigabe Durchflusses = Ja, wird das Relais Freigabe Durchfluss deaktiviert.`；`Ist Stopp bei Alarm = Ja, schalten die Strahler aus.`
- 描述：`Die UV-Transmission liegt unter der Minimum Design-UVT oder UVT liegt unter dem Minimum der validierten Grenze.` → UV 透光率低于最小设计 UVT 或低于验证下限。
- 可能原因：`UV-Transmission des Wassers entspricht nicht den Anforderungen.`；`UVT-Messgerät ist defekt.`。
- 处置：`Betriebsstunden der UV-Strahler überprüfen`；`Ein-/Ausschaltungen der UV-Strahler überprüfen`；`Bei mehr als 14.000 Betriebsstunden UV-Strahler austauschen`；`Ggf. defekte Strahler austauschen`；`UV-Sensor reinigen`；`Quarzrohre reinigen`；`Das "Off Specification"-Wasser ordnungsgemäß entsorgen`；`Ggf. Wischerringe austauschen`；`Wenn zutreffend, -Neustart drücken oder -Fern-Start-Signal aktivieren`。

#### 12.7-r14 `Warnung: UVT zu gering`（p105）

- 优先级/延时：低/无；系统动作：`Warnmeldung.`
- 描述：`Die UV-Transmission liegt unter der Warngrenze Design-UVT` → UV 透光率低于设计 UVT 警告限值。
- 可能原因：该行未单列 `Mögliche Ursachen`（由 UVT 低于警告限值直接触发）。
- 处置：`UVT Messgerät und Signal-Kalibrierung überprüfen`。

#### 12.7-r15 `Warnung: Disinf. Out of Spec. (verfügbar bei UVDGM)`（p105）

- 优先级/延时：低/无；系统动作：`- Warnmeldung und Off Specification-Signal`
- 描述：`Nur für UVDGM: Desinfektion entspricht nicht den Anforderungen` → 仅 UVDGM 模式：消毒不满足要求。
- 可能原因（原文 `Mögliche Gründe`）：`Alarm: Durchfluss hoch`；`Alarm: Fehler Strahler`；`Alarm: UV zu gering`；`Alarm: Logi zu niedrig`；`Alarm: UVT zu gering`；`Alarm: Komm. Fehler EA-Board`；`Alarm: Komm. Fehler Rack`；`Alarm: Komm. Fehler EVG`；`Alarm: Durchfl. Signalfehler`；`Alarm: UVT Signalfehler`。
- 处置：`Das "Off Specification"-Wasser ordnungsgemäß entsorgen`；`Durchfluss stoppen`。

#### 12.7-r16 `Warnung: Strhl.-Nutzungsdauer abgelaufen`（p106）

- 优先级/延时：低/未列；系统动作：`Warnmeldung`
- 描述：`Die UV-Strahler überschreiten die von Wedeco garantierten Betriebsstunden.` → UV 灯管超过 Wedeco 保证运行小时数。
- 可能原因：该行未单列 `Mögliche Ursachen`（由灯管运行小时超保证值触发）。
- 处置：`UV-Strahler austauschen`；`Neustart drücken`。

#### 12.7-r17 `Warnung: Wischerring-Nutzungsdauer abgelaufen`（p106）

- 优先级/延时：低/未列；系统动作：`Warnmeldung`
- 描述：`Wischerringe überschreiten Lebensdauer-Grenzwert`；`Beachten Sie das Kapitel Analgen-Display.` → 擦拭环超过寿命限值。
- 可能原因：该行未单列 `Mögliche Ursachen`（由擦拭环寿命计数超限触发）。
- 处置：`Wischerringe austauschen`；`Beachten Sie das Kapitel Austausch Wischerringe und Sensorbürsten`（维护章节为每 30,000 次擦洗循环）。

#### 12.7-r18 `Warnung: Wischerfehler (wenn vorhanden)`（p106）

- 优先级/延时：低/无；系统动作：`Warnmeldung`；`Das Wischsystem schaltet ab.`；`Die Warnmeldung wird automatisch zurückgesetzt, wenn die Ursache der Warnung behoben ist.`
- 描述：`Das Wischsystem ist ausgefallen.` → 擦拭系统故障/停止工作。
- 可能原因：`Wischer sind blockiert`（擦拭器卡阻）；`Wischsystem ist nicht eingeschaltet`（擦拭系统未开启）。
- 处置：`Regionalen Wedeco Kundendienst kontaktieren`；`Beachten Sie das Kapitel Kontaktadressen`；适用于 `Einstellung Wischer = Wischerbox`。

#### 12.7-r19 `Alarm: Komm. Fehler EA-Board`（p107）

- 优先级/延时：高/无；系统动作：`Alarmmeldung`；`Bei UVDGM: Off Specification-Signal`；`Die UV-Strahler schalten nach Ablauf der Übertemperatur-Zeitverzögerung ab.`；参阅 `Zeit` 的 `Ausschaltzeit`。
- 描述：`Kommunikation zum EA-Board ist gestört.` → 与 EA 板的通信故障。
- 可能原因：`Kabel defekt`；`kein bzw. kein korrekter Anschluss`；`EA-Board defekt`；`EcoTouch defekt`。
- 处置：`Kabel und Stecker überprüfen`；`Das "Off Specification"-Wasser ordnungsgemäß entsorgen`；`Regionalen Wedeco Kundendienst kontaktieren`。

#### 12.7-r20 `Alarm: Komm. Fehler Rack`（p107）

- 优先级/延时：高/无；系统动作：`Alarmmeldung`；`Bei UVDGM: Off Specification-Signal`；按 `Freigabe Durchfluss` 与 `Stopp bei Alarm`：`Ist Freigabe Durchflusses = Ja, wird das Relais Freigabe Durchfluss deaktiviert.`；`Ist Stopp bei Alarm = Ja, schalten die Strahler aus.`
- 描述：`Kommunikation zum Rack ist gestört.` → 与机架（Rack）的通信故障。
- 可能原因：`Kabel defekt`；`kein bzw. kein korrekter Anschluss`；`Flex-Board defekt`；`falsche Busadresse`；`EcoTouch defekt`。
- 处置：`Kabel und Stecker überprüfen`；`Das "Off Specification"-Wasser ordnungsgemäß entsorgen`；`Regionalen Wedeco Kundendienst kontaktieren`。

#### 12.7-r21 `Alarm: Komm. Fehler EVG`（p108）

- 优先级/延时：高/无；系统动作：`Alarmmeldung`；`Bei UVDGM: Off Specification-Signal`；`Die Strahlerleistung wird sofort auf 100% gesetzt.`；`Ist Freigabe Durchflusses = Ja, wird das Relais Freigabe Durchfluss deaktiviert.`；`Ist Stopp bei Alarm = Ja, schalten die Strahler aus.`
- 描述：`Kommunikation zum EVG ist gestört.` → 与 EVG 镇流器的通信故障。
- 可能原因：`Flex-Board defekt`；`EVG defekt`。
- 处置：`Kabel und Stecker überprüfen`；`Das "Off Specification"-Wasser ordnungsgemäß entsorgen`；`Regionalen Wedeco Kundendienst kontaktieren`。

#### 12.7-r22 `Alarm: Durchfl. Signalfehler`（p109）

- 优先级/延时：高/无；系统动作：`Alarmmeldung`；`Bei UVDGM: Off Specification-Signal`；`Die Strahlerleistung wird auf 100% erhöht.`；`Die Alarmmeldung wird automatisch zurückgesetzt, wenn die Ursache der Warnung behoben ist.`；`Ist Freigabe Durchflusses = Ja, wird das Relais Freigabe Durchfluss deaktiviert.`；`Ist Stopp bei Alarm = Ja, schalten die Strahler aus.`
- 描述：`Strom außerhalb des gültigen Bereichs (>20,5mA or < 3,5mA*)`；`*nur 4-20mA` → 流量信号电流超出有效范围。
- 可能原因：`Kabel defekt`；`Durchflussmesser nicht / nicht korrekt angeschlossen`；`Kommunikation zur SPS ist gestört`。
- 处置：`Kabel und Stecker überprüfen`；`Durchflussmessgerät und Signal-Kalibrierung überprüfen`；`Wenn zutreffend, Industrie-bus-Anbindung überprüfen. Linkstatus muss AKTIV sein.`；`Wenn zutreffend, -Neustart drücken oder -Fern-Start-Signal aktivieren`。

#### 12.7-r23 `Alarm: UVT Signalfehler`（p110）

- 优先级/延时：高/无；系统动作：`Alarmmeldung`；`Bei UVDGM: Off Specification-Signal`；`Die Strahlerleistung wird auf 100% erhöht.`；`Die Alarmmeldung wird automatisch zurückgesetzt, wenn die Ursache der Warnung behoben ist.`；`Ist Freigabe Durchflusses = Ja, wird das Relais Freigabe Durchfluss deaktiviert.`；`Ist Stopp bei Alarm = Ja, schalten die Strahler aus.`
- 描述：`Strom außerhalb des gültigen Bereichs (>20,5mA or < 3,5mA*)`；`*nur 4-20mA` → UVT 信号电流超出有效范围。
- 可能原因：`Kabel defekt`；`kein bzw. kein korrekter Anschluss`；`Kommunikation zur SPS ist gestört`。
- 处置：`Kabel und Stecker überprüfen`；`UVT-Messgerät und Signal-Kalibrierung überprüfen`；`UVT im Laborfotometer überprüfen`；`Das "Off Specification"-Wasser ordnungsgemäß entsorgen`；`Wenn zutreffend, Industrie-bus-Anbindung überprüfen. Linkstatus muss AKTIV sein.`；`Wenn zutreffend, -Neustart drücken oder -Fern-Start-Signal aktivieren`。

#### 12.7-r24 `Warnung: UV wird angepasst`（p111）

- 优先级/延时：低/未列；系统动作：`Alarmmeldung und Off Specification-Signal`；`Die Strahlerleistung wird gerade erhöht, um das Desinfektionsziel zu erreichen. Eine ausreichende Desinfektion ist in dieser Phase möglicherweise nicht gewährleistet.`
- 描述：`Betriebsphase, in der die Warngrenze unterschritten wird und gleichzeitig die UV-Leistung zur Erreichung des Desinfektionsziels nachgeregelt wird.` → 低于警告限值且 UV 功率正在上调以达到消毒目标的运行阶段。
- 可能原因：该行未单列 `Mögliche Ursachen`（属控制调节过渡状态）。
- 处置：`Das "Off Specification"-Wasser ordnungsgemäß entsorgen.`。

## 3. 与现有消毒/加药、格栅/脱水条目的差异、阈值、传感器与疑点（A3）

- 与 dosing-pump（ProMinent Sigma/2 S2Ba、Grundfos DDA）、integrated-dosing-system（ProMinent DSUa）的差异：本设备是物理 UV 照射消毒，不含计量泵、药液桶、背压阀、脉动阻尼器、加药管路或化学计量投加；核心执行部件是 UV 灯管、石英套管、EVG 镇流器和可选机械擦拭机构，故障信号来自 UV 强度传感器、UVT 分析仪、流量计、温度传感器、柜温开关和通信总线，不沿用加药泵的吸液阀/隔膜/流量报警阈值或 DSUa 的配液/搅拌/液位故障。
- 与次氯酸钠/二氧化氯/臭氧发生器、加氯机的边界：本设备无化学药剂制备、无氯酸盐/亚氯酸盐反应、无臭氧放电管/氧源；不得把消毒副产物、余氯、投加量等条目搬入；也不得把 UV 低强度报警写成“余氯不足”。
- 与格栅/脱水/输送设备的差异：无栅条、螺旋、滤带、污泥含水率、轴承振动等故障；本手册故障表没有机械卡阻/过载电流条目，唯一机械运动是可选的擦拭系统（Wischer），且其故障仅列 `Wischer sind blockiert` / `Wischsystem ist nicht eingeschaltet`，处置为联系 Wedeco 服务，不含现场拆解步骤。
- 传感器差异：本线有 UV 强度传感器（连续测灯管强度）、可选 UVT 测量仪（4–20 mA）、流量信号（4–20 mA）、可选温度传感器（4–20 mA）与功率信号（可选 4–20 mA）；无明渠液位传感器/溢流堰/水位控制闸门，故不得把“水位低/溢流堰”作为本线原因；`Durchfl. zu ger.` 与 `Übertemperatur Reaktor` 的原因分别是流量低于报警限值和反应器水量不足/流量过小，不等同于明渠液位开关。
- 阈值/参数边界：手册正文未给出 Spektron 各型号的额定流量、最小 UVT、UVI/剂量报警值、反应器超温延时具体秒数、灯管功率/电流；这些由随机技术数据表（第 154 页未能抽取）和 EcoTouch 项目参数设定。明确可引用的数字仅有：柜温 >50°C、灯管 >14,000 运行小时更换、擦拭环 30,000 次、传感器至少每 15 个月更换/校准（认证系统 10,000 h/2 年）、流量过低延时 4 min、4–20 mA 越界 >20.5/<3.5 mA、存储 +5–40°C/<75% RH。不得把其他 UV 品牌或污水处理 UV 的剂量/UVT 阈值套入本线。
- 疑点/缺口：
  1. 第 154 页技术数据表为图片/空白，无法核到具体型号流量/UVT/功率；需主审决定是否仅按现有正文建线，或在 B 前补查同版本官方数据表。
  2. 本手册是德语版，且实际下载源为第三方经销商服务器而非 xylem.com；provenance 层级待主审确认（建议 `third_party_copy`）。
  3. `Warnung: UV wird angepasst`（12.7-r24）原文 `Aktion durch UV Anlage` 写 `Alarmmeldung und Off Specification-Signal`，但该行优先级为 `niedrig` 且标题为 `Warnung`，原文自相矛盾；按原文保留，不擅自改成 Alarm。
  4. 12.7-r6 原文标题出现双冒号 `Warnung:: Signalfehler Leistung (Option)`，按原文保留，B 施工引用标题时可用描述句避开双冒号差异。
  5. `Alarm: Durchfl. zu ger.` 原文写延时 `4 min`，其他行 `Zeitverzögerung` 多写 `Ja über Zeiten-Display / Zeit`，具体秒数未给出，不推算。
  6. 本手册覆盖闭式管道饮用水 UV；不覆盖明渠 UV（无水位/堰门/明渠清洗机构），如后续要收明渠式 UV 应另立系列/主源，不能把本表条目套到明渠。

## 4. A4 改动文件

- `references/manuals/uv-disinfection-wedeco.md`（本文件）
- `子agent交接/共享施工单-内容扩充137-UV消毒设备.md`（A 区）
- 未改动 `references/catalog.yaml`、`references/provenance.yaml`、`references/faults/`、`references/unknown-trees/`、`tests/`、README、SKILL、docs。