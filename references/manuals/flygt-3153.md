# Flygt 3153 安装、运行和维护手册摘录（德文原文 + 项目中文翻译）

- 文档：Flygt 3153 Montage-, Betriebs- und Wartungshandbuch，文档号 895519_13.0（页脚：895519_13.0_de.DE_2012-08_IOM.3153.091/.095/.181/.185/.350/.390/.800/.810/.820/.830/.840/.850）
- 原文链接：http://documentlibrary.xylemappliedwater.com/wp-content/blogs.dir/22/files/2012/11/flygt-3153-iom.pdf
- 摘录日期：2026-12-24
- 说明：原文为德文。本文件保留第 7 章 Fehlerbehebung（PDF 第 68–72 页 / 手册第 66–70 页）的德文原文，并附项目中文翻译；中文翻译不是 Xylem 官方中文版，仅用于中文检索、追问和条目字段。`validate.py` 校验的 `quote` 一律使用德文原文。
- 适用：Flygt 3153 系列，手册列出的型号为 3153.091/.095/.181/.185/.350/.390/.800/.810/.820/.830/.840/.850。技术样本（Lenntech / Motralec 的 Flygt 3153 50 Hz Technical Specification）把 3153.350（非防爆）和 3153.390（防爆）列为 Hard-Iron™ Chopper 切割型；本条目按切割型潜水排污泵归类，具体型式以现场铭牌核对。本手册不覆盖其他 Flygt 系列。

## 7 Fehlerbehebung（PDF 第 68–72 页 / 手册第 66–70 页，德文原文）

### 7.1 Die Pumpe startet nicht

| Ursache | Abhilfemaßnahme |
| --- | --- |
| Am Bedienfeld wurde ein Alarmsignal ausgelöst. | Kontrollieren Sie: • Ob sich das Laufrad frei dreht. • Dass die Sensoranzeiger keinen Alarm anzeigen. • Ob der Überlastschutz ausgelöst hat. Wenn das Problem noch nicht behoben ist: Wenden Sie sich an die Servicewerkstatt von Xylem vor Ort. |
| Die Pumpe startet nicht automatisch, kann aber von Hand gestartet werden. | Kontrollieren Sie: • Ob der Startniveauschalter funktioniert. Säubern oder ggf. ersetzen. • Ob alle Verbindungen intakt sind. • Ob die Relais- und Schaltschützspulen intakt sind. • Ob der Steuerschalter (Man/Auto) in beiden Stellungen Kontakt hat. Prüfen Sie Steuerkreis und Funktionen. |
| Die Anlage erhält keine Spannung. | Kontrollieren Sie: • Ob der Hauptschalter eingeschaltet ist. • Ob die Anlaufausrüstung mit Steuerspannung versorgt wird. • Ob die Sicherungen intakt sind. • Ob in allen Phasen der Versorgungsleitung Spannung vorhanden ist. • Ob alle Sicherungen mit Strom versorgt und sicher in den Sicherungshalterungen befestigt sind. • Ob der Überlastschutz ausgelöst hat. • Ob das Motorkabel beschädigt ist. |
| Das Laufrad sitzt fest. | Reinigen Sie: • das Laufrad • den Sumpf, um eine erneute Verstopfung des Laufrades zu vermeiden. Wenn das Problem weiterhin besteht, sehen Sie in einem Wartungshandbuch von Flygt im Internet nach oder nehmen Sie Kontakt mit dem XYLEM-Service-Shop vor Ort auf. Geben Sie immer die Seriennummer Ihrer Pumpe an, wenn Sie sich an Xylem wenden, siehe Produktbeschreibung. |

### 7.2 Die Pumpe schaltet nicht ab, wenn ein Füllstandssensor verwendet wird

| Ursache | Abhilfemaßnahme |
| --- | --- |
| Die Pumpe kann den Sumpf nicht bis zum Stoppniveau entleeren. | Kontrollieren Sie: • Ob die Verrohrung bzw. der Druckabgang undicht ist. • Ob das Laufrad verstopft ist. • Ob die Rückschlagklappe(n) ordnungsgemäß funktioniert/-en. • Ob die Pumpe über genügend Kapazität verfügt. Zur Information: Wenden Sie sich an die Servicewerkstatt von Xylem vor Ort. |
| Es liegt eine Störung der Niveaumessausrüstung vor. | • Niveauschalter reinigen. • Prüfen Sie die Niveauschalter auf korrekte Funktion. • Prüfen Sie den Schaltschütz und den Regelkreis. • Ersetzen Sie sämtliche fehlerhaften Bauteile. |
| Das Stoppniveau ist zu niedrig. | Erhöhen Sie das Stoppniveau. Wenn das Problem weiterhin besteht, sehen Sie in einem Wartungshandbuch von Flygt im Internet nach oder nehmen Sie Kontakt mit dem XYLEM-Service-Shop vor Ort auf. Geben Sie immer die Seriennummer Ihrer Pumpe an, wenn Sie sich an Xylem wenden, siehe Produktbeschreibung. |

### 7.3 Die Pumpe schaltet ein-aus-ein mit kurzen Zeitabständen

| Ursache | Abhilfemaßnahme |
| --- | --- |
| Die Pumpe startet aufgrund eines Rückflusses, der den Sumpf wieder bis auf das Startniveau füllt. | Kontrollieren Sie: • Ob der Abstand zwischen den Start- und Stoppniveaus ausreichend ist. • Ob die Rückschlagklappe(n) ordnungsgemäß funktioniert/-en. • Ob die Länge des Abflussrohres zwischen Pumpe und dem ersten Rückschlagventil kurz genug ist. |
| Ob die Selbsthaltefunktion des Schaltschützes ordnungsgemäß funktioniert. | Kontrollieren Sie: • Die Anschlüsse des Schützes. • Die Spannung im Steuerkreis im Hinblick auf die Nennspannungen an der Spule. • Die Funktion des Stoppniveauschalters. • Ob der Spannungsabfall im Netz beim Einschaltstrom zum Bruch der Selbsthaltefunktion des Schaltschützes führt. Wenn das Problem weiterhin besteht, sehen Sie in einem Wartungshandbuch von Flygt im Internet nach oder nehmen Sie Kontakt mit dem XYLEM-Service-Shop vor Ort auf. Geben Sie immer die Seriennummer Ihrer Pumpe an, wenn Sie sich an Xylem wenden, siehe Produktbeschreibung. |

### 7.4 Die Pumpe läuft, aber der Motorschutz löst aus

| Ursache | Abhilfemaßnahme |
| --- | --- |
| Der Motorschutz ist zu niedrig eingestellt. | Stellen Sie den Motorschutzschalter gemäß dem Typenschild und - falls vorhanden - dem Kabeldiagramm ein. |
| Das Laufrad lässt sich mit der Hand nur schwer drehen. | • Reinigen Sie das Laufrad. • Reinigen Sie den Pumpensumpf. • Prüfen Sie, dass das Laufrad ordnungsgemäß eingestellt ist. |
| Die Antriebseinheit erhält nicht auf allen drei Phasen die korrekte Spannung. | • Überprüfen Sie die Sicherungen. Ersetzen Sie die ausgelösten Sicherungen. • Wenn die Sicherungen intakt sind, benachrichtigen Sie einen zertifizierten Elektriker. |
| Die Phasenströme sind unterschiedlich oder zu hoch. | Wenden Sie sich an die Servicewerkstatt von Xylem vor Ort. |
| Die Isolierung zwischen den Phasen und der Masse im Stator ist defekt. | 1. Prüfen Sie den Isolationswiderstand zwischen den Phasen sowie zwischen jeder Phase und Masse mit einem Isolationsmesser. Überprüfen Sie mit einem Isolationsmessgerät mit 1000 VDC, ob der Widerstand zwischen den Phasen und zwischen einer beliebigen Phase und der Masse > 5 MΩ ist. 2. Wenn der Widerstand darunter liegt: Wenden Sie sich an die Servicewerkstatt von Xylem vor Ort. |
| Die Dichte des Fördermediums ist zu hoch. | Stellen Sie sicher, dass die maximale Dichte 1100 kg/m3 beträgt. • Tauschen Sie das Laufrad aus, oder • Verwenden Sie eine besser geeignete Pumpe. • Wenden Sie sich an die Servicewerkstatt von Xylem vor Ort. |
| Der Überlastschutz verzeichnet eine Störung. | Wechseln Sie den Überlastschutz aus. Wenn das Problem weiterhin besteht, sehen Sie in einem Wartungshandbuch von Flygt im Internet nach oder nehmen Sie Kontakt mit dem XYLEM-Service-Shop vor Ort auf. Geben Sie immer die Seriennummer Ihrer Pumpe an, wenn Sie sich an Xylem wenden, siehe Produktbeschreibung. |

### 7.5 Die Pumpe liefert zu wenig oder gar kein Wasser

| Ursache | Abhilfemaßnahme |
| --- | --- |
| Die Drehrichtung des Laufrades stimmt nicht. | • Tauschen Sie bei einer Dreiphasenpumpe zwei Phasenleiter. • Bei einer Einphasenpumpe: Wenden Sie sich an die Servicewerkstatt von Xylem vor Ort. |
| Ein Ventil oder mehrere Ventile befinden sich in der falschen Stellung. | • Stellen Sie die Ventile zurück, die sich in einer falschen Stellung befinden. • Ersetzen Sie die Ventile bei Bedarf. • Überprüfen Sie, ob alle Ventile gemäß dem Medienfluss korrekt installiert sind. • Überprüfen Sie, ob sich alle Ventile korrekt öffnen. |
| Das Laufrad lässt sich mit der Hand nur schwer drehen. | • Laufrad reinigen. • Reinigen Sie den Pumpensumpf. • Prüfen Sie, dass das Laufrad ordnungsgemäß eingestellt ist. |
| Die Rohrleitungen sind verstopft. | Reinigen Sie die Rohrleitungen, um einen ungehinderten Durchfluss sicherzustellen. |
| Die Rohre und Verbindungen sind undicht. | Suchen Sie die Leckagen und dichten Sie diese ab. |
| Das Laufrad, die Pumpe und das Gehäuse weisen Verschleißspuren auf. | Tauschen Sie die verschlissenen Teile aus. |
| Der Flüssigkeitsstand ist zu niedrig. | • Prüfen Sie, ob der Füllstandssensor richtig eingestellt ist. • Fügen Sie abhängig von der Installationsart Hilfsmittel zum Füllen der Pumpe hinzu, wie z. B. ein Fußventil. Wenn das Problem weiterhin besteht, sehen Sie in einem Wartungshandbuch von Flygt im Internet nach oder nehmen Sie Kontakt mit dem XYLEM-Service-Shop vor Ort auf. Geben Sie immer die Seriennummer Ihrer Pumpe an, wenn Sie sich an Xylem wenden, siehe Produktbeschreibung. |

## 中文翻译（项目翻译，非 Xylem 官方中文版）

### 7.1 泵不启动

| 原因 | 处置 |
| --- | --- |
| 控制面板上触发了报警信号。 | 检查：叶轮是否自由转动；传感器指示是否无报警；过载保护是否已动作。问题仍未解决时，联系当地 Xylem 服务车间。 |
| 泵不能自动启动，但可以手动启动。 | 检查：启动液位开关是否正常，必要时清洁或更换；所有接线是否完好；继电器和接触器线圈是否完好；控制开关（手动/自动）在两个位置是否都接通；检查控制回路和功能。 |
| 装置没有收到电压。 | 检查：主开关是否合上；启动设备是否有控制电压；保险丝是否完好；供电三相是否都有电压；所有保险丝是否带电并牢固固定在熔断器座内；过载保护是否动作；电机电缆是否损坏。 |
| 叶轮卡住。 | 清理叶轮和集水井，防止叶轮再次堵塞。问题仍存在时，查阅 Flygt 网上维修手册或联系当地 XyleM 服务店，并提供泵的序列号。 |

### 7.2 使用液位传感器时泵不停止

| 原因 | 处置 |
| --- | --- |
| 泵无法把集水井排空到停止液位。 | 检查：管道或排出侧是否泄漏；叶轮是否堵塞；止回阀是否正常；泵容量是否足够。容量不足时联系当地 Xylem 服务车间。 |
| 液位测量设备故障。 | 清洁液位开关；检查液位开关功能；检查接触器和控制回路；更换所有损坏部件。 |
| 停止液位设得太低。 | 调高停止液位。问题仍存在时，查阅 Flygt 网上维修手册或联系当地 XyleM 服务店，并提供泵的序列号。 |

### 7.3 泵短时间间隔内反复启停

| 原因 | 处置 |
| --- | --- |
| 回流把集水井重新灌到启动液位，导致泵启动。 | 检查：启动液位与停止液位间距是否足够；止回阀是否正常；泵到第一个止回阀之间的排出管是否足够短。 |
| 接触器自保持功能是否正常（手册原文列在原因栏）。 | 检查：接触器接线；控制回路电压与线圈额定电压是否匹配；停止液位开关功能；启动电流时电网压降是否导致接触器自保持失效。问题仍存在时，查阅 Flygt 网上维修手册或联系当地 XyleM 服务店，并提供序列号。 |

### 7.4 泵运行但电机保护动作

| 原因 | 处置 |
| --- | --- |
| 电机保护整定值太低。 | 按铭牌（如有，并按电缆图）设置电机保护开关。 |
| 用手盘叶轮很困难。 | 清理叶轮；清理集水井；检查叶轮是否调整正确。 |
| 驱动单元三相没有都得到正确电压。 | 检查保险丝，更换已动作的保险丝；保险丝完好时通知持证电工。 |
| 相电流不一致或过高。 | 联系当地 Xylem 服务车间。 |
| 定子相间和对地绝缘损坏。 | 用绝缘表测量相间及每相对地绝缘电阻；用 1000 V DC 兆欧表确认相间及任意相对地绝缘 > 5 MΩ；低于此值联系当地 Xylem 服务车间。 |
| 输送介质密度过高。 | 确认最大密度为 1100 kg/m³；更换叶轮、改用更合适的泵，或联系当地 Xylem 服务车间。 |
| 过载保护装置故障。 | 更换过载保护。问题仍存在时，查阅 Flygt 网上维修手册或联系当地 XyleM 服务店，并提供序列号。 |

### 7.5 泵水量太少或不出水

| 原因 | 处置 |
| --- | --- |
| 叶轮转向错误。 | 三相泵互换两根相线；单相泵联系当地 Xylem 服务车间。 |
| 一个或多个阀门位置不对。 | 把位置不对的阀门复位，必要时更换；按介质流向检查所有阀门是否装对；检查所有阀门是否开到位。 |
| 用手盘叶轮很困难。 | 清理叶轮；清理集水井；检查叶轮是否调整正确。 |
| 管道堵塞。 | 清理管道，保证流通顺畅。 |
| 管道和接头泄漏。 | 找出泄漏并密封。 |
| 叶轮、泵和泵壳有磨损迹象。 | 更换磨损零件。 |
| 液位太低。 | 检查液位传感器设定是否正确；按安装型式增加灌泵措施（如底阀）。问题仍存在时，查阅 Flygt 网上维修手册或联系当地 XyleM 服务店，并提供序列号。 |

## 安全与参数摘录（德文原文 + 中文）

- 温度传感器报警温度（手册第 3 章 Überwachungsausrüstung）：`Die Temperaturfühler sprechen bei 140 °C an.`（温度传感器在 140 °C 动作）。本项目 Flygt 3102/3127/3085 手册为 125 °C，3153 本手册为 140 °C，不得跨系列套用。
- 泄漏传感器：`Die Pumpe ist mit einem Inspektionssensor FLS10 ausgerüstet, um Flüssigkeit im Inspektionsraum zu melden.`（泵配 FLS10 检查传感器，用于报告检查腔内进液）。
- 应用极限（手册第 73 页 / 手册第 71 页）：介质最高温度 40 °C；带冷却夹套的热液版本最高 70 °C；防爆泵最高 40 °C；介质最大密度 1100 kg/m³；pH 5.5–14；最大浸没深度 20 m。
- 电机数据：3153.091/.095/.181/.185/.350/.390 为鼠笼式异步电机；3153.800/.810/.820/.830/.840/.850 为永磁同步电机、直接启动；50/60 Hz，三相；每小时最多均匀分布 30 次启动。