# Flygt 3301 安装、运行和维护手册摘录（西班牙文原文 + 项目中文翻译）

- 文档：Flygt 3301 Manual de instalación, funcionamiento y mantenimiento
- 文档号 / 版本：`90049605_1.0`（封面；手册内未印版本日期或版权年）
- 页数：86 页（PDF）/ 手册印刷页 1–85
- 语言：西班牙文（ES）
- 原文链接：https://hidrasrl.com.ar/fichas/(M9)%203301.180.pdf
- 托管方：Hidra SRL（hidrasrl.com.ar，阿根廷水工设备/工程商）网站资料页托管的 Xylem 原版西语 IOM PDF；封面与页脚带 Hidra 联系方式（非 Xylem 官网直链）
- 摘录日期：2026-12-25
- 说明：原文为西班牙文。本文件只摘录项目会引用的条文，非全文；中文翻译不是 Xylem 官方中文版，仅用于中文检索、追问和条目字段。`validate.py` 校验的 `quote` 一律使用西班牙文原文。
- 页码换算：PDF 页 = 手册印刷页 + 1（如印刷页 79 = PDF 第 80 页）。
- 适用：Flygt 3301 系列（手册第 3.1 节表列 10 个型号：3301.090/.095/.180/.185/.660/.670/.800/.810/.820/.830；均为 N 液压；具体型号按现场铭牌核对）。本手册不覆盖其他 Flygt 系列。

## 产品描述与型号线索（PDF 第 12–19 页 / 印刷页 11–18）

PDF 第 12 页（3.1 Productos incluidos）型号表（按原表）：

| 型号 | 非防爆版 | 防爆版 | IE3 高效电机 | N 液压 | 叶轮材质 |
| --- | --- | --- | --- | --- | --- |
| 3301.090 |  | X |  | X | 灰铸铁（Hierro gris） |
| 3301.095 |  | X |  | X | Hard-Iron |
| 3301.180 | X |  |  | X | 灰铸铁 |
| 3301.185 | X |  |  | X | Hard-Iron |
| 3301.660 | X |  |  | X | 不锈钢（Acero inoxidable） |
| 3301.670 |  | X |  | X | 不锈钢 |
| 3301.800 | X |  | X | X | 灰铸铁 |
| 3301.810 |  | X | X | X | 灰铸铁 |
| 3301.820 | X |  | X | X | Hard-Iron |
| 3301.830 |  | X | X | X | Hard-Iron |

- "La bomba es sumergible y funciona con un motor eléctrico."
- "El producto está diseñado para mover aguas residuales, sedimentos, agua sin procesar y agua limpia."
- "No utilice la unidad en líquidos muy corrosivos."
- 压力等级（PDF 第 13 页）："BA Presión baja"、"MT Presión medio"、"AL Presión alta"（按原西班牙文印刷）。

PDF 第 13–14 页（3.2 Diseño de la bomba，零件表）：

- "Impulsor N, impulsor semiabierto con dos álabes"
- "La bomba de abono hidráulico F utiliza un impulsor S abierto con dos álabes y con función de interrupción"
- "Para abono hidráulico F, el eje también está equipado con un mecanismo de embrague"
- "Cámara de inspección: Equipada con un sensor de fugas FLS10 para evitar dañar el motor"
- "Alojamientos del sello: Incluye un refrigerante que lubrica y enfría los sellos; la carcasa funciona como capa intermedia entre el líquido bombeado y el motor eléctrico"
- "Refrigeración sin camisa: La bomba se enfría mediante el líquido circundante."
- "Refrigeración con camisa: El motor se enfría mediante un sistema de refrigeración de circuito cerrado. Una bomba de refrigerante integrada hace circular el refrigerante cuando la bomba se pone en funcionamiento."
- "Motor: Para obtener información acerca del motor, consulte Referencias técnicas en la página 84."
- "Cojinetes principales: Consistente en dos cojinetes de bolas de contacto angular de dos hileras"
- "Cojinete de soporte: Consistente en un cojinete de bolas de dos hileras"

PDF 第 16–17 页（3.7 Aprobaciones → Aprobaciones del producto para lugares peligrosos）：

- 适用型号："3301.090"、"3301.095"、"3301.670"、"3301.810"、"3301.830"
- EN / ATEX："Directiva ATEX 2014/34/UE"；"II 2 G Ex db h IIB T3 Gb"；"I M2 Ex db h I Mb"
- IECEx："IECEx scheme 02"；"Ex db h IIB T3 Gb"；"Ex db h l Mb"
- FM / CSA Ex："Explosion proof for use in Class I, Div. 1, Group C and D"（FM 另有粉尘与 Class III 条款）
- UKEx："UK SI 2016 No. 1107"

## 监控设备与传感器（PDF 第 14–15、45–46、86 页 / 印刷页 13–14、44–45、85）

PDF 第 14–15 页（3.3 Equipo de supervisión）：

- "Es posible utilizar los siguientes sistemas de supervisión: • MiniCAS II • MAS 801 • MAS 711"
- "El estátor tiene tres contactos térmicos conectados en serie."
- "Los contactos térmicos activan la alarma y detienen la bomba en caso de temperatura alta."
- FLS10："Detecta líquido"；"Instalado en la cámara de inspección"；"Se recomienda para bombas en posición vertical"
- 选配 Pt100："Ubicaciones opcionales: • Bobinado del estátor • Cojinete principal • Cojinete de soporte"
- 选配 FLS："Ubicación opcional: • Caja de derivaciones"
- 选配 VIS 10："Mide la vibración de 1 eje"；"Se encuentra en la caja de derivaciones"
- 选配 PEM（MAS 801）："Contiene un sensor de vibración de 3 ejes integrado"；"Contiene la información de la placa de datos de la bomba"
- "El equipo de monitoreo debe diseñarse de manera que sea posible evitar un reinicio automático."
- "Todos los detectores térmicos o dispositivos de protección térmica suministrados con la bomba deben estar instalados y en uso en todo momento."

PDF 第 45 页（4.7.7 MiniCAS，FLS10 y contactos térmicos 表）：

| Valor | Descripción |
| --- | --- |
| ∞ ohm | Temperatura alta |
| 1200 Ohm | OK |
| 430 Ohm | Fuga |

PDF 第 86 页（8.3 Características del sensor）：

- Contacto térmico："De 0 a 3 ohmios, excepto si los cables son largos"；"Los contactos térmicos se abren a 140 °C (285 °F)"
- Termistor："Un termistor, 50–100 ohm"；"Tres termistores en serie, 150–300 ohm"
- Pt100："100 Ohm a 0 ºC"；"107,79 ohm a temperatura ambiente 20 °C (68 °F)"；"138,5 Ohm a 100 ºC"；"La resistencia aumenta 0,385 ohm por cada °C."；"No conecte el transductor Pt100 a una tensión superior a 2,5 V."
- FLS："Normal: 1530 ohmios"；"Alarma: 330 ohmios"
- FLS10："Normal: 1200 ohmios"；"Alarma: 430 ohmios"
- VIS 10："4–20 mA"

## 起动前的绝缘检查与报警处置（PDF 第 54、62、83 页 / 印刷页 53、61、82）

PDF 第 54 页（5.3 Arranque de la bomba）：

- "Realice una prueba de aislamiento de fase a tierra. Para pasar la prueba, el valor debe superar los 5 megaohmios."
- "Asegúrese de que la rotación del impulsor sea la correcta."

PDF 第 62 页（6.5.1 Inspección）：

- "Utilice un megóhmetro de 1.000 V como máximo."
- "Compruebe que la resistencia entre los conductores de tierra y fase sea superior a 5 megaohmios."
- "Valor normal de aproximadamente 1530 ohmnios, alarma de aproximadamente 330 ohmnios."（原文如此拼写）
- "Compruebe que el punto de congelación es inferior a -13 °C."
- 检查表保有 "juntas tóricas del tapón del aceite"（油堵 O 形圈）字样。

## 冷却液（PDF 第 60 页 / 印刷页 59）

PDF 第 60 页（6.4.2 Llenar de refrigerante）：

- "Utilice un refrigerante compuesto por una mezcla de un 70 % de agua desionizada o destilada y un 30 % de monopropilenglicol DOWCAL 200E."
- "Debe usarse agua desionizada o destilada en la mezcla de agua-glicol."
- 用量表（按原表印刷）：

| Bomba | Con camisa de refrigeración | Sin camisa de refrigeración |
| --- | --- | --- |
| 3301.090/.095/.180/.185/.660/.670 | 42 (44,8) | 11 (11,6) |
| 3085.800/810/820/830 | 55 (58,1) | 11 (11,6) |

（第二行原文印作 "3085.800/810/820/830"，疑为 "3301.800/810/820/830" 的旧版残留，见项目备注。）

## 应用限值与电机数据（PDF 第 85–86 页 / 印刷页 84–85）

PDF 第 85 页（8.1 Límites de aplicación）：

- Temperatura del líquido："40 °C (104 °F) máximo"；"Para instalaciones P y S sin camisa de refrigeración, la bomba solo se puede poner en funcionamiento cuando el nivel del pozo está al menos 10 mm (0,4 pulg.) sobre la cubierta del estátor."
- "Modelo para líquidos calientes: 70 ºC (158°F) máximo"；"La versión para líquidos calientes debe tener una camisa de refrigeración."
- pH："5,5–14"
- Densidad del líquido："1100 kg/m³ (9,2 lb por galón americano) máximo"
- Profundidad de inmersión："Máximo 20 m (65 pies)"

PDF 第 85 页（8.2 Información del motor）：

- Motor type："Inducción de jaula de ardilla"；Frequency："50 Hz o 60 Hz"；Supply："Trifásico"
- Starting method："• Arranque directo • Estrella-triángulo • Motor de arranque suave • Unidad de frecuencia variable (VFD)"
- "N.º máx. de arranques para cada hora 30 arranques por cada hora distribuidos de manera uniforme"
- "Cumplimiento del código IEC 60034-1"；"Variación de la tensión sin sobrecalentamiento ±10%, si no está funcionando de manera continua a plena carga."；"Tolerancia del desequilibrio de tensión 2%"
- "Clase de aislamiento del estátor H (180 °C [356 °F])"
- "Encapsulación del motor La encapsulación del motor es conforme a IP68."

## 7 Solución de problemas（PDF 第 80–84 页 / 手册印刷页 79–83，西班牙文原文）

> 原文说明：本章节号齐全：7.1 电气排故（无原因表）、7.2–7.6 五个现象小节。`cause_key` 直接采用原手册节号 7.2–7.6（与 3202 按顺序补号不同）。

PDF 第 80 页（7.1 Solución de problemas eléctricos）：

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

### 7.3 La bomba no se detiene al utilizar un sensor de nivel

PELIGRO: Peligro de aplastamiento

Las piezas en movimiento pueden enredarse o aplastarse. Desconecte siempre y bloquee la electricidad antes de realizar el mantenimiento de la unidad para evitar que arranque automáticamente de manera repentina. De lo contrario, puede causar lesiones graves o la muerte.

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

### 7.6 La bomba no saca agua o saca muy poca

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

### 7.1 电气排故（无原因表）

危险：触电危险。对带电控制柜排故会使人员接触危险电压。电气排故必须由持证电工完成。

排故时遵循：除必须带电检查外，断开并锁定电源；恢复供电前确认机组周围无人；检查电气设备时使用万用表、试灯（通断测试器）、接线图。

### 7.2 泵不启动

危险：挤压危险。运动部件可能缠绕或挤压。维修前必须断电并锁定，防止突然自动启动，否则可能造成重伤或死亡。

注意：电机保护动作后不要反复复位，否则可能损坏设备。

| 原因 | 处置 |
| --- | --- |
| 控制柜面板已触发报警。 | 检查：叶轮能否顺畅转动；传感器指示是否未显示报警；过载保护是否未动作。 |
| 泵不能自动启动，但可以手动启动。 | 检查：启动液位调节器是否工作，必要时清洁或更换；所有接线是否完好；继电器和接触器线圈是否完好；控制开关（手动/自动）两个位置是否都接通。检查控制回路及功能。 |
| 装置没有收到电压。 | 检查：主开关是否合上；启动设备是否有控制电压；熔断器是否完好；供电线路三相是否都有电压；所有熔断器是否带电并牢固固定在熔断器座上；过载保护是否未动作；电机电缆是否损坏。 |
| 叶轮卡住。 | 清理：叶轮；集水井（防止叶轮再次堵塞）。 |

若问题仍存在，联系当地销售或服务代表；报修时始终提供产品序列号（见第 11 页产品描述）。

### 7.3 使用液位传感器时泵不停止

危险：挤压危险（同上）。

| 原因 | 处置 |
| --- | --- |
| 泵无法把集水井抽到停止液位。 | 检查：管道或排出连接是否泄漏；叶轮是否卡住；止回阀是否正常；泵能力是否足够。需要信息时联系当地销售或服务代表。 |
| 液位检测设备工作不正常。 | 清洁液位调节器；检查液位调节器功能；检查接触器和控制回路；更换所有损坏件。 |
| 停止液位设得太低。 | 调高停止液位。 |

若问题仍存在，联系当地销售或服务代表；报修时始终提供产品序列号（见第 11 页产品描述）。

### 7.4 泵快速连续启停

| 原因 | 处置 |
| --- | --- |
| 泵因回流启动：回流把集水井重新灌到启动液位。 | 检查：启动液位与停止液位之间距离是否足够；止回阀是否正常；泵与第一个止回阀之间的排出管长度是否足够短。 |
| 接触器自保持功能不良。 | 检查：接触器接线；控制回路电压与线圈额定电压的关系；启停液位调节器功能；启动冲击时线路电压降是否导致接触器自保持失灵。 |

若问题仍存在，联系当地销售或服务代表；报修时始终提供产品序列号（见第 11 页产品描述）。

### 7.5 泵在运行但电机保护跳闸

危险：挤压危险（同上）。注意：电机保护动作后不要反复复位。

| 原因 | 处置 |
| --- | --- |
| 电机保护整定值设得太低。 | 按铭牌（如适用，并按接线图）设置电机保护。 |
| 用手盘叶轮很困难。 | 清理叶轮；清理集水井；检查叶轮是否调整正确。 |
| 电机单元三相没有收到全电压。 | 检查熔断器，更换已动作的熔断器；熔断器完好则通知持证电工。 |
| 相电流不一致或过高。 | 联系当地销售或服务代表。 |
| 定子相间及对地绝缘损坏。 | 1. 用绝缘测试仪，以 1000 V DC 绝缘/通断测试仪检查相间及任意相对地绝缘是否 > 5 MΩ。2. 若绝缘低于该值：联系当地销售或服务代表。 |
| 输送液体密度过高。 | 确认最大密度为 1,100 kg/m³（9.2 lb/US gal）；更换叶轮，或改用更合适的泵，或联系当地销售或服务代表。 |
| 过载保护本身工作不正常。 | 更换过载保护。 |

若问题仍存在，联系当地销售或服务代表；报修时始终提供产品序列号（见第 11 页产品描述）。

### 7.6 泵不出水或出水很少

危险：挤压危险（同上）。注意：电机保护动作后不要反复复位。

| 原因 | 处置 |
| --- | --- |
| 叶轮转向错误。 | 三相泵：互换两根相线；单相泵：联系当地销售或服务代表。 |
| 一个或多个阀门位置不对。 | 把位置不对的阀门复位；必要时更换阀门；按介质流向检查所有阀门是否安装正确；检查所有阀门是否都能正常开启。 |
| 用手盘叶轮很困难。 | 清理叶轮；清理集水井；检查叶轮是否调整正确。 |
| 管道堵塞。 | 清理管道，保证流动顺畅。 |
| 管道和接头泄漏。 | 找出泄漏并密封。 |
| 叶轮、泵和泵壳有磨损迹象。 | 更换磨损零件。 |
| 液位太低。 | 检查液位传感器设定是否正确；按安装型式增加引水措施，例如底阀。 |

若问题仍存在，联系当地销售或服务代表；报修时始终提供产品序列号（见第 11 页产品描述）。

## 项目备注（非原文）

- 本手册为 Xylem 西语 IOM `90049605_1.0`（86 页 PDF），由阿根廷 Hidra SRL 网站资料页托管；封面/页脚有 Hidra 联系方式，但正文、页眉页脚和章节结构均为 Xylem 原版格式。手册内未见印刷版次日期或版权年，版本仅能按封面文件号 `90049605_1.0` 记录。
- 型号表（第 3.1 节，PDF 第 12 页）只列 10 个型号（.090/.095/.180/.185/.660/.670/.800/.810/.820/.830），全部标 N 液压；而 Xylem 技术规格 `883456_6.0`（36 页，guradis.lt 托管，仅作对照）列 12 个型号（多 .860/.870），其分类为：标准电机 Gray iron 3301.180（非防爆）/3301.090（防爆）、Hard-Iron 3301.185/.095、Stainless 3301.660/.670；IE3 Gray iron 3301.800/.810、Hard-Iron 3301.820/.830、Stainless 3301.860/.870。零件清单 `885132_2.0`（pompdirect-producten.nl 托管）也出现 3301.870。三者型号范围不一致，见 A3 疑点。
- 零件说明里提到 F 液压（"abono hidráulico F" 用 S 开叶轮并带切断功能、轴带联轴节），但 3.1 型号表中没有任何 F 液压型号；本 IOM 是否覆盖 F 型 3301 需主 Agent 裁决，不能据零件描述推断具体型号。
- 第 60 页冷却液用量表第二行印作 `3085.800/810/820/830`，结合上一行和 IE3 型号推断应为 `3301.800/810/820/830`，但原文确实印错；引用时保留原文，不自行改字。
- 冷却/密封腔工作介质为 `refrigerante`（70% 去离子水或蒸馏水 + 30% 单丙二醇 DOWCAL 200E），不是油；6.4 节是更换冷却液。第 62 页检查表仍出现 "tapón del aceite"（油堵）字样，疑为旧版措辞残留，全手册未见油室/油位/换油章节。
- 与 3202 不同，本手册第 7 章有完整节号：7.1 电气排故、7.2–7.6 五个现象。故障表 23 条原因与 3202 的 5 个现象/23 条结构一一对应，但原文为西班牙文，quote 不能跨系列套用英文 3202/3085 的句子。
- 另找到 pompdired 托管的荷兰文 IOM（PDF 页脚标 `894548_25.0_en-US_2016-08_IOM.3301`，69 页，荷兰文译本）及 Xylem 官网 N 3301 产品页、Lenntech 技术规格页；荷兰文版只作交叉核对（第 7 章为 7.1–7.5 五个现象、无单独 7.1 电气节），不作 quote 来源。