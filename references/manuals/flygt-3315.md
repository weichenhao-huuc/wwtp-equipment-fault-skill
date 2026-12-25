# Flygt 3315 安装、运行和维护手册摘录（西班牙文原文 + 项目中文翻译）

- 文档：Manual de instalación, funcionamiento y mantenimiento — Flygt 3315
- 文档号 / 版本：`899123_26.0`（封面；页脚 `Flygt 3315 Manual de instalación, funcionamiento y mantenimiento`；手册内未见发布日期与 © 年份）
- 页数：89 页（PDF）；正文印刷页 1–88；PDF 页 = 印刷页 + 1（如印刷页 82 = PDF 第 83 页）
- 语言：西班牙文（ES）
- 原文链接：https://hidrasrl.com.ar/fichas/(M10)%203315.180.pdf
- 托管方与来源性质：阿根廷泵类经销商 HIDRA SRL 官网产品资料页（/fichas/）托管的 PDF；封面页在 `ES` 下方叠加 HIDRA SRL 联系方式（`Expertos en obras hídricas`、`www.hidrasrl.com.ar`、`Wapp: +54 9 376 5494489`），正文与页脚为 Xylem 原版西班牙语 IOM `899123_26.0` 格式（PDF 元数据显示 2025-12-23 由 3-Heights PDF Merge Split 合并生成，仅作文件生成日期，不是手册发布日期）
- 摘录日期：2026-12-25
- 说明：原文为西班牙文。本文件只摘录项目会引用的条文，非全文；中文翻译不是 Xylem 官方中文版，仅用于中文检索、追问和条目字段。`validate.py` 校验的 `quote` 一律使用西班牙文原文。
- 适用：Flygt 3315 系列；本手册 §3.1 型号表列 6 个型号，全部为 N 液压：3315.090、3315.095、3315.180、3315.185、3315.660、3315.670。不含 C3315（C 系列通道式叶轮泵，另有手册，不能混用）。本手册为低压系列（§8.2 无中压电压段；§8.1/§8.2 仅列 50/60 Hz、绝缘 H、IP68）。

## 产品描述与型号线索（§3.1–3.2、§3.7，PDF 第 12–17 页 / 印刷页 11–16）

§3.1 型号 / 材料 / 防爆版本（PDF 第 12 页，按原表）：

| Modelo de bomba | Versión no a prueba de explosiones | Versión a prueba de explosiones | Hidráulico N | Material del impulsor |
| --- | --- | --- | --- | --- |
| 3315.090 |  | X | X | Hierro gris |
| 3315.095 |  | X | X | Hard-Iron |
| 3315.180 | X |  | X | Hierro gris |
| 3315.185 | X |  | X | Hard-Iron |
| 3315.660 | X |  | X | Acero inoxidable |
| 3315.670 |  | X | X | Acero inoxidable |

- 6 个型号全为 N 液压；防爆版本为 3315.090 / 3315.095 / 3315.670，非防爆版本为 3315.180 / 3315.185 / 3315.660。
- 叶轮材料：3315.090 与 3315.180 为灰铸铁（Hierro gris），3315.095 与 3315.185 为 Hard-Iron，3315.660 与 3315.670 为不锈钢（Acero inoxidable）。
- 压力等级：LT（Presión baja）、MT（Presión medio）、HT（Presión alta）（PDF 第 13 页）。
- 用途："El producto está diseñado para mover aguas residuales, sedimentos, agua sin procesar y agua limpia. Respete siempre los límites indicados en Technical reference en la página 87."（PDF 第 12 页）
- 禁用："No utilice la unidad en líquidos muy corrosivos."（PDF 第 12 页）
- 叶轮（PDF 第 13 页，部件 8）："Impulsor N, impulsor semiabierto con tres álabes"（N 叶轮，半开式三叶片）。
- 安装型式为 P、S、T、Z（见 §4 安装章节；产品页/样本对照不作为本手册 quote）。

§3.7 防爆批准（PDF 第 16–17 页 / 印刷页 15–16）：
- 适用型号：`3315.090`、`3315.095`、`3315.670`。
- 欧洲 EN / ATEX：`Directiva ATEX 2014/34/UE`；`EN IEC 60079-0:2018, EN 60079-1:2014, EN ISO 80079-36:2016, EN ISO 80079-37:2016`；标记 `II 2 G Ex db h IIB T3 Gb`。
- IECEx：`IECEx scheme 02`；`IEC 60079-0:2017, IEC 60079-1:2014-06, ISO 80079-36:2016, ISO 80079-37:2016`；`Ex db h IIB T3 Gb`。
- FM：`Explosion proof for use in Class I, Div. 1, Group C and D`；`Dust ignition proof for use in Class II, Div. 1, Group E, F and G`；`Suitable for use in Class III, Div. 1, Hazardous Locations`。
- CSA Ex：`Explosion proof for use in Class I, Div. 1, Group C and D`。
- UKEx：`UK SI 2016 No. 1107`；`EN IEC 60079-0:2018, EN 60079-1:2014, EN ISO 80079-36:2016, EN ISO 80079-37:2016`；`II 2 G Ex db h IIB T3 Gb`。
- 原文注："El modo de protección h está garantizado por el concepto de protección c, según se define en la cláusula 5 de la norma ISO 80079-37."

## 监控设备与传感器（§3.3、§4.7.7–4.7.9、§6.5.1、§8.3；PDF 第 14–15、46–52、63–64、89 页）

§3.3 监控系统（PDF 第 14 页 / 印刷页 13）：
- 可用监控系统：`MiniCAS II`、`MAS 801`、`MAS 711`。
- 原文："El equipo de monitoreo debe diseñarse de manera que sea posible evitar un reinicio automático."
- 防爆泵："Todos los detectores térmicos o dispositivos de protección térmica suministrados con la bomba deben estar instalados y en uso en todo momento."

§3.3 标准传感器（PDF 第 14 页）：
- 热触点：`El estátor tiene tres contactos térmicos conectados en serie.`；`Los contactos térmicos activan la alarma y detienen la bomba en caso de temperatura alta.`
- FLS10：`Detecta líquido`；`Instalado en la cámara de inspección`；`Se recomienda para bombas en posición vertical`。

§3.3 可选传感器（PDF 第 15 页 / 印刷页 14）：
- `Pt100, sensor de temperatura analógico`：可选位置为定子绕组（Bobinado del estátor）、主轴承（Cojinete principal）、支撑轴承（Cojinete de soporte）。
- `FLS, sensor de fugas`：可选位置为接线盒（Caja de derivaciones）。
- `Transformador de corriente, utilizado para MAS 801`：测量泵转速与电流。
- `Módulo electrónico de la bomba (PEM), utilizado para MAS 801`：连接泵上所有传感器并通过两根导线通信；内含三轴振动传感器；存铭牌信息、监控设定、测量与服务数据。
- `VIS 10, sensor de vibración, utilizado para MAS 711`：测量单轴振动，位于接线盒。
- `Memoria de la bomba, utilizada para MAS 711`：存监控设定与运行统计。
- PEM 811 端子表（PDF 第 51 页 / 印刷页 50）列有 `CLS, Agua en aceite`（油中水）输入，但本手册未给 CLS 的电流/含水率报警阈值。

§8.3 传感器值（PDF 第 89 页 / 印刷页 88）：
- 热触点："De 0 a 3 ohmios, excepto si los cables son largos"；"Los contactos térmicos se abren a 140 °C (285 °F)"。
- 热敏电阻（Termistor）："Un termistor, 50–100 ohm"；"Tres termistores en serie, 150–300 ohm"。
- Pt100："100 Ohm a 0 ºC"；"107,79 ohm a temperatura ambiente 20 °C (68 °F)"；"138,5 Ohm a 100 ºC"；"La resistencia aumenta 0,385 ohm por cada °C."；"No conecte el transductor Pt100 a una tensión superior a 2,5 V."
- FLS：`Normal: 1530 ohmios`；`Alarm: 330 ohmios`。
- FLS10：`Normal: 1200 ohmios`；`Alarma: 430 ohmios`。

§6.5.1 维护检查（PDF 第 63–64 页 / 印刷页 62–63）：
- 检查腔："Valor normal de aproximadamente 1.200 ohmnios, alarma de aproximadamente 430 ohmnios."（FLS10）
- 接线盒："Valor normal de aproximadamente 1530 ohmnios, alarma de aproximadamente 330 ohmnios."（FLS）
- 温度传感器："No utilice un dispositivo que aplique una tensión superior a 2,5 V."

§4.7.7 MiniCAS 热敏电阻/FLS10 测试表（PDF 第 46、48 页 / 印刷页 45、47）：
- FLS10/热触点：`∞ Ohm` 高温；`1200 Ohm` OK；`430 Ohm` 泄漏；"Los valores tienen un 10 % de tolerancia"。
- 热敏电阻：`R ≤ 100 Ohm` 在 `T=25°C (77°F)`；`R ≤ 550 Ohm` 在 `T=135°C (275°F) (TREF –5°C (23°F))`；`R ≤ 1330 Ohm` 在 `T=145°C (293°F) (TREF +5°C (41°F))`。（原文表如此，阈值符号照录；本手册 §8.3 只给 25 °C 正常阻值，未给 TREF 单独数值）

## 启动、转向与绝缘检查（§4.9、§5.3、§6.5.1、§7.5-r5；PDF 第 53、55、63、86 页）

- §4.9 转向检查（PDF 第 53 页 / 印刷页 52）："Viendo la bomba desde arriba, el impulsor debe girar hacia la derecha."；"Si gira en la dirección contraria, cambie los cables bifásicos (trifásicos) y repita el procedimiento."
- §5.3 起动前（PDF 第 55 页 / 印刷页 54）："Quite los fusibles o abra el interruptor de circuito y compruebe que el impulsor gira libremente."；"Asegúrese de que la rotación del impulsor sea la correcta."
- §6.5.1 绝缘检查（PDF 第 63 页 / 印刷页 62）："Utilice un megóhmetro de 1.000 V como máximo."；"Compruebe que la resistencia entre los conductores de tierra y fase sea superior a 5 megaohmios."；"Haga una comprobación de la resistencia entre fases."
- §7.5-r5 原句（PDF 第 86 页 / 印刷页 85）："Compruebe que el aislamiento entre las fases, y entre cualquier fase y la puesta a tierra, sea > 5 megaohmios con ayuda de un medidor de aislamiento y continuidad de 1.000 V CC."
- §5.1（PDF 第 54 页）："No ponga en marcha nunca la bomba con la línea de descarga bloqueada o la válvula de descarga cerrada."；噪声 "El nivel de ruido de este producto es inferior a 70 dB(A)."
- §6.1：维护后必须做接地连续性试验："Es necesario realizar siempre una prueba de continuidad de tierra después del servicio."
- §6.5.3 报警处置（PDF 第 64 页）：FLS 报警查接线盒是否进水、排干并查 O 形圈/电缆入口；FLS10 报警排干检查腔、检查冷却液位、检查冰点低于 -13 °C，运行一周后复查，若泄漏则排液、更换机械密封单元、换冷却液；Termistor/热触点报警检查冷却液位（带冷却套泵）与启停液位；过载保护报警检查叶轮转动是否顺畅。

## 冷却、密封与维护（§3.2、§6.4–6.5；PDF 第 13–14、57–64 页）

- 无冷却套："La bomba se enfría mediante el líquido circundante."（PDF 第 13 页）
- 带冷却套："El motor se enfría mediante un sistema de refrigeración de circuito cerrado. Una bomba con refrigerante integrado hace circular el refrigerante cuando la bomba se pone en funcionamiento. La camisa de refrigeración también se puede utilizar con un sistema de refrigeración externo."（PDF 第 13 页）
- 外部冷却（PDF 第 14 页）：需要冷却套、进出口管路（M16 螺纹，替代冷却液堵头）、外部冷却系统（软管、取水等）。
- 密封腔：`Alojamientos del sello` — "Incluye un refrigerante que lubrica y enfría los sellos; la carcasa funciona como capa intermedia entre el líquido bombeado y el motor eléctrico."（PDF 第 13 页）
- 冷却液配比（§6.4.2，PDF 第 61 页 / 印刷页 60）："Utilice un refrigerante compuesto por una mezcla de un 70 % de agua desionizada o destilada y un 30 % de monopropilenglicol DOWCAL 200E."；"Si DOWCAL 200E de Dow Chemical Company no está disponible, póngase en contacto con su representante local de Xylem . El monopropilenglicol debe cumplir el estándar de materiales M0800.82.0002 de Xylem."；"Debe usarse agua desionizada o destilada en la mezcla de agua-glicol."
- 冷却液用量（PDF 第 61 页表）：3315 `Con camisa de refrigeración`：`55 (58,1)` L (qt.)；`Sin camisa de refrigeración`：`9.5 (10.0)` L (qt.)。
- 冷却液堵头扭矩 44 Nm (33 lbf·ft)（PDF 第 59、62 页）。
- 维护间隔（§6.5 表，PDF 第 62 页 / 印刷页 61）：首次检查在运行第 1 年；定期检查"Every year at the latest"（原文 `Cada año como máximo`），适用于介质温度 < 40 °C 的正常工况；大修至多 24,000 小时或 6 年（先到），适用于介质温度 < 40 °C 的正常工况；极端/腐蚀/超过 40 °C 工况可能需要更短间隔。
- 本手册没有油室换油/油量/油品牌号章节；密封腔用冷却液（水-丙二醇）润滑和冷却；§6.5.1 只提到更换油塞（tapón del aceite）O 形圈，不给油量。

## 应用限值与电机数据（§8.1–8.2，PDF 第 88 页 / 印刷页 87）

§8.1 Límites de aplicación：
- 液温："40 °C (104 °F) máximo"。
- 无冷却套 P/S 安装："Para instalaciones P y S sin camisa de refrigeración, la bomba solo se puede poner en funcionamiento cuando el nivel del pozo está al menos 10 mm (0,4 pulg.) sobre la cubierta del estátor."
- 暖液型："Modelo para líquidos calientes: 70 ºC (158°F) máximo"；"La versión para líquidos calientes debe tener una camisa de refrigeración."
- pH："pH del medio bombeado (líquido) 5,5–14"。
- 密度："Densidad del líquido 1100 kg/m³ (9,2 lb por galón americano) máximo"。
- 浸没深度："Profundidad de inmersión Máximo 20 m (65 pies)"。

§8.2 Información del motor：
- 电机型式：`Inducción de jaula de ardilla`；频率 `50 Hz o 60 Hz`；三相（`Trifásico`）。
- 启动方式：`Arranque directo`、`Estrella-triángulo`、`Motor de arranque suave`、`Unidad de frecuencia variable (VFD)`。
- 每小时最大启动次数："15 arranques por cada hora distribuidos de manera uniforme"。
- 标准：`IEC 60034-1`；电压波动："±10%, si no está funcionando de manera continua a plena carga."；电压不平衡："2%"。
- 定子绝缘等级："H (180 °C [356 °F])"；电机防护："IP68"。

## 7 Solución de problemas（PDF 第 83–87 页 / 印刷页 82–86，西班牙文原文）

> 原文说明：本章 7.1 为电气排故安全指引（无原因表）；7.2–7.6 为 5 个现象表，合计 23 条原因。`cause_key` 直接采用原手册节号：7.2-r1~r4、7.3-r1~r3、7.4-r1~r2、7.5-r1~r7、7.6-r1~r7。

### 7.1 Solución de problemas eléctricos（PDF 第 83 页 / 印刷页 82）

PELIGRO: Peligro eléctrico

La resolución de problemas de un panel de control activo expone al personal a voltajes peligrosos. La resolución de problemas eléctricos debe realizarse por parte de un electricista cualificado.

Siga estas directrices al solucionar problemas:

- Desconecte y bloquee la corriente eléctrica excepto cuando realice comprobaciones que la necesiten.
- Compruebe que no hay nadie cerca de la unidad cuando vuelva a conectar la alimentación.
- Para examinar los equipos eléctricos utilice lo siguiente:
  – Multímetro universal
  – Lámpara de ensayo (medidor de continuidad)
  – Diagrama de cableado

### 7.2 La bomba no arranca（PDF 第 83–84 页 / 印刷页 82–83）

PELIGRO: Peligro de aplastamiento

Las piezas en movimiento pueden enredarse o aplastarse. Desconecte siempre y bloquee la electricidad antes de realizar el mantenimiento de la unidad para evitar que arranque automáticamente de manera repentina. De lo contrario, puede causar lesiones graves o la muerte.

NOTA:

NO interrumpa la protección del motor repetidamente si se ha activado. Si lo hace, puede dañar el equipo.

| Causa | Solución |
| --- | --- |
| Se ha disparado una alarma en el panel de control. | Compruebe si: • El impulsor gira sin problemas. • Los indicadores del sensor no indican una alarma. • La protección contra sobrecarga no se ha activado. |
| La bomba no arranca automáticamente, pero es posible arrancarla manualmente. | Compruebe si: • El regulador de nivel de arranque funciona. Límpielo o cámbielo si es necesario. • Todas las conexiones están en perfecto estado. • Las bobinas del relé y del contactor están intactas. • El interruptor de control (Man/Auto) hace contacto en ambas posiciones. Compruebe el circuito de control y las funciones. |
| La instalación no recibe tensión. | Compruebe si: • El interruptor principal está conectado. • Hay tensión de control en el equipo de arranque. • Los fusibles están intactos. • Hay tensión en todas las fases de la línea de suministro. • Todos los fusibles tienen potencia y están asegurados a los portafusibles. • La protección contra sobrecarga no se ha activado. • El cable del motor no está dañado. |
| El impulsor está atascado. | Limpiar: • El impulsor • El pozo para evitar que el impulsor vuelva a obstruirse. |

Si el problema persiste, contacte con un representante de ventas o de servicio autorizado. Indique siempre el número de serie del producto; consulte Descripción del producto en la página 11.

### 7.3 La bomba no se detiene al utilizar un sensor de nivel（PDF 第 84 页 / 印刷页 83）

PELIGRO: Peligro de aplastamiento

Las piezas en movimiento pueden enredarse o aplastarse. Desconecte siempre y bloquee la electricidad antes de realizar el mantenimiento de la unidad para evitar que arranque automáticamente de manera repentina. De lo contrario, puede causar lesiones graves o la muerte.

| Causa | Solución |
| --- | --- |
| La bomba no puede vaciar el pozo hasta el nivel de parada. | Compruebe si: • Hay fugas en la tubería o la conexión de descarga. • El impulsor está atascado. • Las válvulas de no retorno funcionan correctamente. • La bomba tiene la capacidad adecuada. Para recibir información: Contacte con un representante de ventas o de servicio autorizado. |
| El equipo de detección de nivel no funciona correctamente. | • Limpie los reguladores de nivel. • Compruebe el funcionamiento de los reguladores de nivel. • Compruebe el contactor y el circuito de control. • Cambie todos los elementos defectuosos. |
| El nivel de parada es demasiado bajo. | Aumente el nivel de parada. |

Si el problema persiste, contacte con un representante de ventas o de servicio autorizado. Indique siempre el número de serie del producto; consulte Descripción del producto en la página 11.

### 7.4 La bomba se pone en marcha y se para en una secuencia rápida（PDF 第 85 页 / 印刷页 84）

| Causa | Solución |
| --- | --- |
| La bomba se enciende debido al flujo de retorno que vuelve a llenar el sumidero hasta el nivel de inicio. | Compruebe si: • La distancia entre los niveles de inicio y parada es suficiente. • Las válvulas de no retorno funcionan correctamente. • La longitud del tubo de descarga entre la bomba y la primera válvula de no retorno es suficientemente corta. |
| La función de retención automática del contacto funciona mal. | Compruebe: • Las conexiones del contactor. • La tensión en el circuito de control en relación con las tensiones nominales en la bobina. • El funcionamiento del regulador de inicio-parada. • Si la caída de tensión en la línea durante la sobretensión de arranque provoca el mal funcionamiento de la función de retención automática del contactor. |

Si el problema persiste, contacte con un representante de ventas o de servicio autorizado. Indique siempre el número de serie del producto; consulte Descripción del producto en la página 11.

### 7.5 La bomba funciona pero el guardamotor salta（PDF 第 85–86 页 / 印刷页 84–85）

PELIGRO: Peligro de aplastamiento

Las piezas en movimiento pueden enredarse o aplastarse. Desconecte siempre y bloquee la electricidad antes de realizar el mantenimiento de la unidad para evitar que arranque automáticamente de manera repentina. De lo contrario, puede causar lesiones graves o la muerte.

NOTA:

NO interrumpa la protección del motor repetidamente si se ha activado. Si lo hace, puede dañar el equipo.

| Causa | Solución |
| --- | --- |
| La protección del motor está establecida a un nivel demasiado bajo. | Establezca la protección del motor según la placa de datos y, si procede, el gráfico de cableado. |
| Es difícil girar el impulsor a mano. | • Limpie el impulsor. • Limpie la fosa húmeda. • Compruebe que el impulsor esté correctamente ajustado. |
| La unidad del motor no recibe tensión plena en las tres fases. | • Examine los fusibles. Cambie los fusibles que se hayan desactivado. • Si los fusibles están intactos, informe a un electricista autorizado. |
| Las corrientes de las fases varían o son demasiado altas. | Contacte con un representante de ventas o de servicio autorizado. |
| El aislamiento entre las fases y la conexión a tierra en el estátor es defectuoso. | 1. Utilice un instrumento de control del aislamiento. Compruebe que el aislamiento entre las fases, y entre cualquier fase y la puesta a tierra, sea > 5 megaohmios con ayuda de un medidor de aislamiento y continuidad de 1.000 V CC. 2. Si el aislamiento es inferior, proceda del siguiente modo: Contacte con un representante de ventas o de servicio autorizado. |
| El líquido bombeado es demasiado denso. | Compruebe que la densidad máxima es de 1.100 kg/m3 (9,2 lib./gal. EE. UU.) • Cambie el impulsor o • Cambie a una bomba más acertada • Contacte con un representante de ventas o de servicio autorizado. |
| El funcionamiento de la protección contra sobrecarga es defectuoso. | Reemplace la protección de sobrecarga. |

Si el problema persiste, contacte con un representante de ventas o de servicio autorizado. Indique siempre el número de serie del producto; consulte Descripción del producto en la página 11.

### 7.6 La bomba no saca agua o saca muy poca（PDF 第 86–87 页 / 印刷页 85–86）

PELIGRO: Peligro de aplastamiento

Las piezas en movimiento pueden enredarse o aplastarse. Desconecte siempre y bloquee la electricidad antes de realizar el mantenimiento de la unidad para evitar que arranque automáticamente de manera repentina. De lo contrario, puede causar lesiones graves o la muerte.

NOTA:

NO interrumpa la protección del motor repetidamente si se ha activado. Si lo hace, puede dañar el equipo.

| Causa | Solución |
| --- | --- |
| El impulsor gira en la dirección errónea. | • Si es una bomba trifásica, intercambie dos cables de fase. • Si es una bomba monofásica, proceda del siguiente modo: Contacte con un representante de ventas o de servicio autorizado. |
| Una o más válvulas están en la posición incorrecta. | • Establezca de nuevo las válvulas que están en mala posición. • Cambie las válvulas en caso necesario. • Compruebe que todas las válvulas están colocadas correctamente y en función del caudal del líquido. • Compruebe que todas las válvulas se abren correctamente. |
| Es difícil girar el impulsor a mano. | • Limpie el impulsor. • Limpie el pozo. • Compruebe que el impulsor esté correctamente ajustado. |
| Las tuberías están obstruidas. | Para asegurarse de que el caudal fluye libremente, limpie los tubos. |
| Las tuberías y juntas pierden líquido. | Busque las fugas y séllelas. |
| Hay muestras de desgaste en el impulsor, la bomba y la carcasa. | Reemplace las piezas desgastadas. |
| El nivel del líquido es demasiado bajo. | • Compruebe que el sensor de nivel está bien configurado. • En función del tipo de instalación, añada algún elemento para cebar la bomba, como por ejemplo una válvula de fondo. |

Si el problema persiste, contacte con un representante de ventas o de servicio autorizado. Indique siempre el número de serie del producto; consulte Descripción del producto en la página 11.

## 中文翻译（项目翻译，非 Xylem 官方中文版）

### 7.1 电气排故

危险：触电危险。带电运行的控制柜排故会使人员接触危险电压，电气回路排故必须由持证电工执行。遵循：除必须带电的检查外，断开并锁定电源；重新送电时确认设备附近无人；检查电气设备使用万用表、试灯（通断表）、接线图。

### 7.2 泵不启动

危险：挤压危险；运动部件可能缠绕/挤压，维护前必须断电并锁定，防止突然自启，否则可能死亡或重伤。注意：电机保护动作后不得反复复位，否则可能损坏设备。

| 原因 | 处置 |
| --- | --- |
| 控制面板报警已触发。 | 确认：叶轮转动顺畅；传感器指示未报警；过载保护未动作。 |
| 泵不能自动启动，但可以手动启动。 | 确认：启动液位调节器正常，必要时清洁或更换；所有接线完好；继电器和接触器线圈完好；控制开关（手动/自动）两位置都接通。检查控制回路和功能。 |
| 设备没有电压。 | 确认：主开关已合上；启动设备有控制电压；熔断器完好；供电线路三相都有电压；全部熔断器容量正确并固定在熔断器座；过载保护未动作；电机电缆未损坏。 |
| 叶轮卡死。 | 清理：叶轮；泵坑（集水井），防止叶轮再次堵塞。 |

若问题持续，联系销售或授权服务代表；必须提供产品序列号（见第 11 页产品描述）。

### 7.3 使用液位传感器时泵不停止

危险：挤压危险（同上）。

| 原因 | 处置 |
| --- | --- |
| 泵无法把泵坑抽空到停止液位。 | 确认：排出管或排出连接处无泄漏；叶轮未卡死；止回阀动作正常；泵能力足够。需要更多信息时联系销售或授权服务代表。 |
| 液位检测设备工作不正常。 | 清洁液位调节器；检查液位调节器动作；检查接触器和控制回路；更换全部损坏件。 |
| 停止液位过低。 | 提高停止液位。 |

若问题持续，联系销售或授权服务代表；必须提供产品序列号。

### 7.4 泵快速启动、停止、再启动

| 原因 | 处置 |
| --- | --- |
| 回流把集水井重新灌到启动液位，导致泵启动。 | 确认：启动液位与停止液位距离足够；止回阀动作正常；泵与第一个止回阀之间的排出管长度足够短。 |
| 接触器自保持功能不良。 | 检查：接触器接线；控制回路电压与线圈额定电压的关系；启停调节器动作；启动冲击时线路电压降是否导致接触器自保持失灵。 |

若问题持续，联系销售或授权服务代表；必须提供产品序列号。

### 7.5 泵运行但电机保护跳闸

危险：挤压危险（同上）。注意：电机保护动作后不得反复复位。

| 原因 | 处置 |
| --- | --- |
| 电机保护整定值过低。 | 按铭牌数据（如适用，按接线图）设置电机保护。 |
| 用手盘叶轮很费力。 | 清理叶轮；清理湿井（泵坑）；确认叶轮调整正确。 |
| 电机单元三相没有收到全电压（三相欠压/缺相）。 | 检查熔断器，更换已动作的熔断器；熔断器完好则通知持证电工。 |
| 相电流波动或过大。 | 联系销售或授权服务代表。 |
| 定子相间及对地绝缘损坏。 | 1. 用绝缘检测仪检查：用 1000 V DC 绝缘/通断表测量，相间及任何一相对地绝缘应 > 5 MΩ。2. 若绝缘低于该值：联系销售或授权服务代表。 |
| 输送液体密度过高。 | 确认最大密度为 1100 kg/m³（9.2 lb/US gal）；更换叶轮，或换用更合适的泵，或联系销售/授权服务代表。 |
| 过载保护功能损坏。 | 更换过载保护。 |

若问题持续，联系销售或授权服务代表；必须提供产品序列号。

### 7.6 泵不出水或出水量很少

危险：挤压危险（同上）。注意：电机保护动作后不得反复复位。

| 原因 | 处置 |
| --- | --- |
| 叶轮转向错误。 | 三相泵互换两根相线；单相泵联系销售或授权服务代表。 |
| 一个或多个阀门位置不正确。 | 重新设定位置错误的阀门；必要时更换阀门；确认全部阀门按液体流向安装正确；确认全部阀门开启正常。 |
| 用手盘叶轮很费力。 | 清理叶轮；清理泵坑；确认叶轮调整正确。 |
| 管道堵塞。 | 清理管道，确保流量畅通。 |
| 管道和接头泄漏。 | 查找泄漏点并密封。 |
| 叶轮、泵和泵壳有磨损迹象。 | 更换磨损件。 |
| 液位过低。 | 确认液位传感器设置正确；按安装型式增加灌泵措施，例如底阀（válvula de fondo）。 |

若问题持续，联系销售或授权服务代表；必须提供产品序列号。

## 项目备注（非原文）

- 本手册为 Xylem 原版西班牙语 IOM `899123_26.0`（89 页 PDF / 印刷页 88，ES），由阿根廷 HIDRA SRL 经销商网站 `/fichas/(M10) 3315.180.pdf` 托管，封面叠加 HIDRA 联系方式，正文为原版；非 Xylem 官网直链。同 3301 的西班牙语手册来源（hidrasrl.com.ar）为同一类经销商托管 PDF。
- 本手册型号表仅 6 个型号：3315.090 / .095 / .180 / .185 / .660 / .670，全部 N 液压；不是 3312（大流量 N 系列，俄文 IOM 887315_5.0，另含 1.2–6.6 kV 中压驱动），也不是 3301（10 个型号，西语 IOM 90049605_1.0）；不要把 3312/3301 的型号、驱动单元、冷却液量、故障表节号套到 3315。
- 本手册为低压泵手册：§8.2 只给 50/60 Hz、三相、DOL/星三角/软启动/VFD、15 次/h、±10% 电压（非满载连续时）、2% 不平衡、H 级绝缘、IP68；没有 1.2–6.6 kV 中压段，也没有 862/872/863/873/882/892/883/893 等驱动单元。
- 本手册 §7 有独立 7.1 电气排故节（无原因表），现象表从 7.2 开始：7.2 4 条、7.3 3 条、7.4 2 条、7.5 7 条、7.6 7 条，共 23 条；与 3301 西语版风格一致（3301 也是 7.2–7.6 五现象 23 条），与 3202 英文版 7.1–7.5（无独立电气节）不同；因此 `cause_key` 用 7.2–7.6，不能照抄 3202 的 7.1–7.5。
- 冷却液为 70% 去离子/蒸馏水 + 30% 单丙二醇 DOWCAL 200E（Xylem 材料标准 M0800.82.0002）；用量：带冷却套 55 L (58.1 qt)，无冷却套 9.5 L (10.0 qt)。与 3312（76–195 L 或 11.5 L）不同，与 3301 也不同，B 阶段不能互套。
- 本手册没有油室换油量/油品牌号章节；密封腔由冷却液润滑和冷却，不要把 3312/3301 的油室/石蜡油内容写进 3315 triage。
- CLS 只作为 PEM 811 可选输入 `CLS, Agua en aceite` 出现（PDF 第 51 页）；本手册未给 CLS 的 4–8 mA/27–33 mA/30% 含水率阈值（这些出现在 3301/3312 手册），B 阶段不要引用别册 CLS 阈值。
- 本手册 §3.7 防爆适用 3315.090 / .095 / .670（`II 2 G Ex db h IIB T3 Gb` / `Ex db h IIB T3 Gb`）；与 3312 的 `Ex db` 标记（无 h）不同；本手册没有按驱动单元列 ATEX 的 5 型号大表。
- 传感器：标准热触点（3 只串联，140 °C 断开，0–3 Ω）+ FLS10（检查腔，正常 1200 Ω / 报警 430 Ω）；可选 Pt100（定子绕组/主轴承/支撑轴承）、FLS（接线盒，正常 1530 Ω / 报警 330 Ω）、电流互感器、PEM（三轴振动）、VIS 10（单轴振动）、泵记忆；监控系统 MiniCAS II / MAS 801 / MAS 711。没有 3312 的中压 PTC 155 °C / A=155 °C、B=145 °C 报警设定。
- 维护间隔：首年首次检查；定期检查每年一次；大修至多 24,000 h 或 6 年（先到）；正常工况介质温度 < 40 °C。
- 来源核验：HIDRA SRL 页面为阿根廷经销商产品资料页；PDF 内页有 Xylem 文档号 `899123_26.0` 与统一页脚，未见版权年份/发布日期；不把 hidrasrl 页面日期或 PDF 合并日期当作手册版本日期。