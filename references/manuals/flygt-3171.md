# Flygt 3171 安装、运行和维护手册摘录（西班牙文原文 + 项目中文翻译）

- 文档：Flygt 3171 Manual de instalación, funcionamiento y mantenimiento，文档号 90049305_1.0（92 页，西班牙文，封面标注 90049305_1.0 与语言代码 ES）
- 原文链接：https://hidrasrl.com.ar/fichas/(M7)%20NP%203171.pdf
- 来源性质：阿根廷水利工程公司 Hidra SRL 网站托管的 Xylem 原版 PDF 全文（封面加印 Hidra 联系横幅）；不是 Xylem 官网链接，下载日期 2026-12-25。
- 摘录日期：2026-12-25
- 说明：原文为西班牙文。本文件保留第 7 章 Solución de problemas（PDF 第 86–90 页 / 手册第 84–88 页）的西班牙文原文，并附项目中文翻译；中文翻译不是 Xylem 官方中文版，仅用于中文检索、追问和条目字段。`validate.py` 校验的 `quote` 一律使用西班牙文原文。各节前的 PELIGRO / NOTA 警示框未逐节抄录，本文件只保留 7.1 的电气安全段和故障表、节末说明。
- 版本说明：本系列另有较早英文版 895383_12.0（2012-08，68 页）和荷兰文版（底稿 895383_18.0_en-US_2016-08，65 页）。三版故障表同为 5 个现象、23 条原因，但型号清单、节号与措辞不同；本摘录只收录 90049305_1.0 原文，不混入其他版本。版本对照见手册卡 `A-flygt-3171-手册卡.md`。
- 适用：Flygt 3171 系列。第 3.1 节 Productos incluidos 列出 15 个型号：3171.091 / .095 / .181 / .185 / .350 / .360 / .390 / .660 / .670 / .800 / .810 / .820 / .830 / .840 / .860；其中 3171.350、3171.390 的液压型式为 Hidráulico F Desmenuzador，3171.360、3171.840 为 Hidráulico F Abono，其余 11 个为 Hidráulico N；液压型式和材质逐型号见表。本手册不覆盖 3069、3085、3102、3127、3153 等其他 Flygt 系列。

## 3.1 Productos incluidos（PDF 第 13 页 / 手册第 11 页，原表整理）

原表列头为 Modelo de bomba / Versión no a prueba de explosiones / Versión a prueba de explosiones / Motores de alta eficiencia (IE3) / Hidráulico F Desmenuzador / Hidráulico F Abono / Hidráulico N / Material del impulsor（Hierro gris / Hierro fundido nodular / Hard-Iron / Acero inoxidable）。下表按原表勾选（X）整理为一行一型号：

| Modelo de bomba | 防爆版本 | 非防爆版本 | IE3 | 液压型式（原表列名） | 叶轮材质 |
| --- | --- | --- | --- | --- | --- |
| 3171.091 | X |  |  | Hidráulico N | Hierro gris |
| 3171.095 | X |  |  | Hidráulico N | Hard-Iron |
| 3171.181 |  | X |  | Hidráulico N | Hierro gris |
| 3171.185 |  | X |  | Hidráulico N | Hard-Iron |
| 3171.350 |  | X |  | Hidráulico F Desmenuzador | Hard-Iron |
| 3171.360 |  | X |  | Hidráulico F Abono | Hierro fundido nodular |
| 3171.390 | X |  |  | Hidráulico F Desmenuzador | Hard-Iron |
| 3171.660 |  | X |  | Hidráulico N | Acero inoxidable |
| 3171.670 | X |  |  | Hidráulico N | Acero inoxidable |
| 3171.800 |  | X | X | Hidráulico N | Hierro gris |
| 3171.810 | X |  | X | Hidráulico N | Hierro gris |
| 3171.820 |  | X | X | Hidráulico N | Hard-Iron |
| 3171.830 | X |  | X | Hidráulico N | Hard-Iron |
| 3171.840 |  | X | X | Hidráulico F Abono | Hard-Iron |
| 3171.860 |  | X | X | Hidráulico N | Acero inoxidable |

第 3.7 节 Aprobaciones 列出的防爆（EN/IEC/FM/CSA Ex/UKEx）型号为：3171.091、3171.095、3171.390、3171.670、3171.810、3171.830。

## 3.3 Equipo de supervisión（PDF 第 15–16 页 / 手册第 13–14 页，原文摘录）

Hay sensores estándar y sensores opcionales conectados al equipo de supervisión.

El equipo de monitoreo debe diseñarse de manera que sea posible evitar un reinicio automático.

Es posible utilizar los siguientes sistemas de supervisión:

- MiniCAS II
- MAS 801
- MAS 711

Bombas con aprobado antideflagrante

Todos los detectores térmicos o dispositivos de protección térmica suministrados con la bomba deben estar instalados y en uso en todo momento.

El propietario del sitio es responsable de la selección, la instalación y el correcto mantenimiento de los equipos de monitoreo funcional para la protección del motor.

Sensores

Estos sensores siempre se incluyen en la bomba.

Contactos térmicos

- El estátor tiene tres contactos térmicos conectados en serie.
- Los contactos térmicos activan la alarma y detienen la bomba en caso de temperatura alta.

FLS10, interruptor de flotador

- Detecta líquido
- Instalado en la cámara de inspección
- Se recomienda para bombas en posición vertical

Memoria de la bomba y sensores, opcional

Termistores PTC

- Detectan si hay temperatura alta
- Activan la alarma en caso de temperatura alta
- Conectados en serie

Pt100, sensor de temperatura analógico

Ubicaciones opcionales:

- Bobinado del estátor
- Cojinete principal
- Cojinete de soporte

FLS, sensor de fugas

Ubicación opcional:

- Caja de derivaciones

Transformador de corriente, utilizado para MAS 801

Mide la velocidad y la corriente de la bomba

Módulo electrónico de la bomba (PEM), utilizado para MAS 801

- Se interconecta con todos los sensores de la bomba y comunica los valores de medición a través de dos cables
- Contiene un sensor de vibración de 3 ejes integrado

VIS 10, sensor de vibración, utilizado para MAS 711

- Mide la vibración de 1 eje
- Se encuentra en la caja de derivaciones

## 8.1 Límites de aplicación / 8.2 Información del motor / 8.3 Características del sensor（PDF 第 91–92 页 / 手册第 89–90 页，原文摘录，按行整理）

8.1 Límites de aplicación

- Temperatura del líquido 40 °C (104 °F) máximo
- Modelo para líquidos calientes: 70 ºC (158°F) máximo
- La versión para líquidos calientes debe tener una camisa de refrigeración.
- pH del medio bombeado (líquido) 5,5–14
- Densidad del líquido 1100 kg/m³ (9,2 lb por galón americano) máximo
- Profundidad de inmersión Máximo 20 m (65 pies)

8.2 Información del motor

- Tipo de motor Inducción de jaula de ardilla
- Frecuencia 50 Hz o 60 Hz
- Alimentación Trifásico
- Método de arranque
  - Arranque directo
  - Estrella-triángulo
  - Motor de arranque suave
  - Unidad de frecuencia variable (VFD)
- N.º máx. de arranques para cada hora 30 arranques por cada hora distribuidos de manera uniforme
- Variación de la tensión sin sobrecalentamiento ±10%, si no está funcionando de manera continua a plena carga.
- Tolerancia del desequilibrio de tensión 2%
- Clase de aislamiento del estátor H (180 °C [356 °F])
- Encapsulación del motor La encapsulación del motor es conforme a IP68.

8.3 Características del sensor

Contacto térmico

- De 0 a 3 ohmios, excepto si los cables son largos
- Los contactos térmicos se abren a 140 °C (285 °F)

Termistor

Resistencia a temperatura normal:

- Un termistor, 50–100 ohm
- Tres termistores en serie, 150–300 ohm

Pt100

- 100 Ohm a 0 ºC
- 107,79 ohm a temperatura ambiente 20 °C (68 °F)
- 138,5 Ohm a 100 ºC
- La resistencia aumenta 0,385 ohm por cada °C.

FLS

- Normal: 1530 ohmios
- Alarm: 330 ohmios

FLS10

- Normal: 1200 ohmios
- Alarma: 430 ohmios

VIS 10

- 4–20 mA

## 7 Solución de problemas（PDF 第 86–90 页 / 手册第 84–88 页，西班牙文原文）

### 7.1 Solución de problemas eléctricos

PELIGRO: Peligro eléctrico

La resolución de problemas de un panel de control activo expone al personal a voltajes peligrosos. La resolución de problemas eléctricos debe realizarse por parte de un electricista cualificado.

Siga estas directrices al solucionar problemas:

- Desconecte y bloquee la corriente eléctrica excepto cuando realice comprobaciones que la necesiten.
- Compruebe que no hay nadie cerca de la unidad cuando vuelva a conectar la alimentación.
- Para examinar los equipos eléctricos utilice lo siguiente:
  – Multímetro universal
  – Lámpara de ensayo (medidor de continuidad)
  – Diagrama de cableado

### 7.2 La bomba no arranca

| Causa | Solución |
| --- | --- |
| Se ha disparado una alarma en el panel de control. | Compruebe si: • El impulsor gira sin problemas. • Los indicadores del sensor no indican una alarma. • La protección contra sobrecarga no se ha activado. |
| La bomba no arranca automáticamente, pero es posible arrancarla manualmente. | Compruebe si: • El regulador de nivel de arranque funciona. Límpielo o cámbielo si es necesario. • Todas las conexiones están en perfecto estado. • Las bobinas del relé y del contactor están intactas. • El interruptor de control (Man/Auto) hace contacto en ambas posiciones. Compruebe el circuito de control y las funciones. |
| La instalación no recibe tensión. | Compruebe si: • El interruptor principal está conectado. • Hay tensión de control en el equipo de arranque. • Los fusibles están intactos. • Hay tensión en todas las fases de la línea de suministro. • Todos los fusibles tienen potencia y están asegurados a los portafusibles. • La protección contra sobrecarga no se ha activado. • El cable del motor no está dañado. |
| El impulsor está atascado. | Limpiar: • El impulsor • El pozo para evitar que el impulsor vuelva a obstruirse. |

Si el problema persiste, contacte con un representante de ventas o de servicio autorizado. Indique siempre el número de serie del producto; consulte Descripción del producto en la página 11.

### 7.3 La bomba no se detiene al utilizar un sensor de nivel

| Causa | Solución |
| --- | --- |
| La bomba no puede vaciar el pozo hasta el nivel de parada. | Compruebe si: • Hay fugas en la tubería o la conexión de descarga. • El impulsor está atascado. • Las válvulas de no retorno funcionan correctamente. • La bomba tiene la capacidad adecuada. Para recibir información: Contacte con un representante de ventas o de servicio autorizado. |
| El equipo de detección de nivel no funciona correctamente. | • Limpie los reguladores de nivel. • Compruebe el funcionamiento de los reguladores de nivel. • Compruebe el contactor y el circuito de control. • Cambie todos los elementos defectuosos. |
| El nivel de parada es demasiado bajo. | Aumente el nivel de parada. |

Si el problema persiste, contacte con un representante de ventas o de servicio autorizado. Indique siempre el número de serie del producto; consulte Descripción del producto en la página 11.

### 7.4 La bomba se pone en marcha y se para en una secuencia rápida

| Causa | Solución |
| --- | --- |
| La bomba se enciende debido al flujo de retorno que vuelve a llenar el sumidero hasta el nivel de inicio. | Compruebe si: • La distancia entre los niveles de inicio y parada es suficiente. • Las válvulas de no retorno funcionan correctamente. • La longitud del tubo de descarga entre la bomba y la primera válvula de no retorno es suficientemente corta. |
| La función de retención automática del contacto funciona mal. | Compruebe: • Las conexiones del contactor. • La tensión en el circuito de control en relación con las tensiones nominales en la bobina. • El funcionamiento del regulador de inicio-parada. • Si la caída de tensión en la línea durante la sobretensión de arranque provoca el mal funcionamiento de la función de retención automática del contactor. |

Si el problema persiste, contacte con un representante de ventas o de servicio autorizado. Indique siempre el número de serie del producto; consulte Descripción del producto en la página 11.

### 7.5 La bomba funciona pero el guardamotor salta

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

### 7.6 La bomba no saca agua o saca muy poca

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

### 7.1 电气故障排查

危险：触电危险

对处于带电状态的控制柜进行故障排查会让人员暴露在危险电压下。电气故障排查必须由具备资质的电工完成。

按以下要求排查：

- 除需要进行带电测量的检查外，断开电源并挂牌上锁。
- 重新接通电源前，确认机组附近没有人。
- 检查电气设备时使用：万用表；试灯（通断测试仪）；接线图。

### 7.2 泵不启动

| 原因 | 处置 |
| --- | --- |
| 控制柜面板已触发报警。 | 检查：叶轮能否顺畅转动；传感器指示是否未显示报警；过载保护是否未动作。 |
| 泵不能自动启动，但可以手动启动。 | 检查：启动液位调节器是否工作，必要时清洁或更换；所有接线是否完好；继电器和接触器线圈是否完好；控制开关（手动/自动）在两个位置是否都接通。检查控制回路和功能。 |
| 装置未收到电压。 | 检查：主开关是否合上；启动设备是否有控制电压；熔断器是否完好；供电线路三相是否都有电压；所有熔断器是否都有电并牢固安装在熔断器座上；过载保护是否未动作；电机电缆是否损坏。 |
| 叶轮卡住。 | 清理：叶轮；集水井（防止叶轮再次堵塞）。 |

如果问题仍然存在，请联系授权销售或服务代表。联系时请始终说明产品序列号；参见第 11 页“产品描述”。

### 7.3 使用液位传感器时泵不停止

| 原因 | 处置 |
| --- | --- |
| 泵无法把集水井抽空到停止液位。 | 检查：管道和/或排出连接是否无泄漏；叶轮是否卡住；止回阀是否工作正常；泵的能力是否足够。需要了解信息时：联系授权销售或服务代表。 |
| 液位检测设备工作不正常。 | 清洁液位调节器；检查液位调节器是否工作正常；检查接触器和控制回路；更换所有损坏部件。 |
| 停止液位设得过低。 | 调高停止液位。 |

如果问题仍然存在，请联系授权销售或服务代表。联系时请始终说明产品序列号；参见第 11 页“产品描述”。

### 7.4 泵频繁启停（快速循环启停）

| 原因 | 处置 |
| --- | --- |
| 因回流把集水井重新灌到启动液位，泵再次启动。 | 检查：启动液位与停止液位之间的距离是否足够；止回阀是否工作正常；泵与第一个止回阀之间的排出管长度是否足够短。 |
| 接触器的自保持功能失灵。 | 检查：接触器接线；控制回路电压与线圈额定电压的关系；启停液位调节器的工作情况；启动冲击时线路电压降是否导致接触器自保持功能失灵。 |

如果问题仍然存在，请联系授权销售或服务代表。联系时请始终说明产品序列号；参见第 11 页“产品描述”。

### 7.5 泵在运行但电机保护（热过载继电器）跳闸

| 原因 | 处置 |
| --- | --- |
| 电机保护整定值设得过低。 | 按铭牌（如适用，并按电缆表）设置电机保护。 |
| 用手转动叶轮很困难。 | 清理叶轮；清理集水井；检查叶轮是否调整正确。 |
| 电机单元三相未获得满电压。 | 检查熔断器，更换已动作的熔断器；熔断器完好则通知持证电工。 |
| 各相电流波动或过高。 | 联系授权销售或服务代表。 |
| 定子相间及对地绝缘损坏。 | 1. 使用绝缘测试仪器。用 1000 V DC 绝缘与导通测试仪检查相间以及任一相对地绝缘是否 > 5 MΩ。2. 若绝缘低于该值：联系授权销售或服务代表。 |
| 输送的液体密度过高。 | 确认最大密度为 1100 kg/m³（9.2 lb/US gal）。更换叶轮，或改用更合适的泵，或联系授权销售或服务代表。 |
| 过载保护装置本身故障。 | 更换过载保护。 |

如果问题仍然存在，请联系授权销售或服务代表。联系时请始终说明产品序列号；参见第 11 页“产品描述”。

### 7.6 泵出水量太少或不出水

| 原因 | 处置 |
| --- | --- |
| 叶轮转向错误。 | 三相泵：互换两根相线；单相泵：联系授权销售或服务代表。 |
| 一个或多个阀门处于错误位置。 | 把位置错误的阀门复位；必要时更换阀门；按介质流向检查所有阀门是否安装正确；检查所有阀门是否都能正常开启。 |
| 用手转动叶轮很困难。 | 清理叶轮；清理集水井；检查叶轮是否调整正确。 |
| 管道堵塞。 | 为保证流量畅通，清理管道。 |
| 管道和接头漏液。 | 查找泄漏并密封。 |
| 叶轮、泵和泵壳出现磨损迹象。 | 更换磨损部件。 |
| 液位过低。 | 检查液位传感器设定是否正确；按安装类型增加引水措施，例如底阀。 |

如果问题仍然存在，请联系授权销售或服务代表。联系时请始终说明产品序列号；参见第 11 页“产品描述”。

## 项目备注（非原文）

- 本节 7.2、7.3、7.4、7.5、7.6 每节表格之后，原手册都单独排一段“Si el problema persiste, contacte con un representante de ventas o de servicio autorizado. Indique siempre el número de serie del producto; consulte Descripción del producto en la página 11.”；较早英文版 895383_12.0 把同样意思的句子写在各节最后一行原因（The impeller is stuck / The stop level is set too low / The self-holding function… / There is a malfunction in the overload protection / The liquid level is too low）的处置格里，不能把两版的位置混用。
- 7.2 第 1 行原因（控制柜报警）在本版手册只有 3 条检查项，没有较早英文版“If the problem still persists: Contact the local Xylem service shop.”这一句。
- 节号 7.1–7.6 只存在于 90049305_1.0（ES）及荷兰文版（7.1–7.5）；较早英文版 895383_12.0 的 Troubleshooting 各级标题不印节号，引用英文版时必须写清用的是哪一版。