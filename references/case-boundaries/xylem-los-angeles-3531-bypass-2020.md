# 案例：美国洛杉矶应急旁通 4 台 Flygt 3531（335 HP，24 英寸）——堵塞检测：电机电流上升、流量下降，反冲洗处理（Xylem，WEFTEC 2020 案例）

- 作者：Xylem（厂商案例页，未署个人作者；列名 Xylem Rental Solutions）
- 标题：Emergency bypass solution enables critical repairs for aging sewer line in Los Angeles
- 来源：Xylem 官网 WEFTEC 2020 案例故事 PDF（xylem.com/siteassets/about-xylem/newsroom/events/weftec/2020/case-stories/docs/xrscs009_la_bypass_2020.pdf）
- 发布时间：2020（WEFTEC 2020 资料；PDF 未标具体月日）
- 原文：https://www.xylem.com/siteassets/about-xylem/newsroom/events/weftec/2020/case-stories/docs/xrscs009_la_bypass_2020.pdf
- 摘录日期：2026-12-25
- 型号与对应关系：原文只写“Flygt 3531, 335HP, 24-inch electric submersible sewage pumps”，**未写 N 或 C 前缀**。Xylem N 3531 产品页写排出接口 500 mm（约 19 11/16 英寸，US 页写 20 inches），C 3531 产品页也写 500 mm；原文“24-inch”与两者现行产品页都不完全一致（可能指 24 英寸 HDPE 排出管或旧款/租赁机队配置，原文未解释）。335 HP≈250 kW，落在 N3531 8 极 125–400 kW 范围，也落在 C3531 同功率段。故**不能确认是 N3531**；按严格 N/C 区分，本案例只作**边界记录**，不作 N3531 正式案例。
- 对照 N3531 IOM `885392_3.0`：原文写“When a pump started to clog, the pump’s motor amps would rise and the flow would drop.”（泵开始堵塞时电机电流上升、流量下降），并以“backflushing the pump”（反冲洗泵）处理，控制面板提供堵塞检测并报警；这与 7.5 低流量现象方向相近，但 IOM 7.5-r4 的原因是“Трубопроводы засорены.”（**管道**堵塞），不是泵/叶轮缠绕（ragging）；7.1-r4“Рабочее колесо заклинило.”（叶轮卡死）会导致泵不能转，与本例仍运行、电流升高不同。**不挂 7.5-r4（管道堵塞）或 7.1-r4（叶轮卡死）**；堵塞检测与反冲洗属控制策略，不是 IOM 故障表原因，不新增原因。
- 性质与边界：Xylem 厂商案例（商业宣传，非独立第三方/政府文件）；无序列号、无 N/C、无具体泵型配置、无故障拆检；4 台泵、40 MGD 旁通、24 英寸 HDPE 管、20/35 英尺坑深均为项目参数，不是 N3531 单泵能力或阈值；反冲洗 <5 分钟为该项目操作经验（检索摘要提到，原文正文未给固定时长），不写成 N3531 要求。

## 中文摘要

洛杉矶北出口污水干管一段面临坍塌风险，需紧急旁通。Xylem 与 Artukovich 在 Avenue 19 处 35 英尺深污水管上方开挖 20 英尺深吸入坑，布置 4 台 Flygt 3531（335 HP，24 英寸）潜污泵，2 主 2 备，交替布置；峰值流量 40 MGD，旁通系统 24 MGD。因空间紧张和缠绕（ragging）风险，泵安装在通常用于永久泵站的导轨系统上；每台泵配 Godwin 变频器，可自动启停维持液位，并入 Godwin 高级远程监控控制面板，可手机/平板/电脑远程控制。控制面板提供堵塞检测：泵开始堵塞时电机电流上升、流量下降，系统提示泵值守人员，按既定步骤反冲洗泵处理堵塞。

## 原文摘录

> 来源：https://www.xylem.com/siteassets/about-xylem/newsroom/events/weftec/2020/case-stories/docs/xrscs009_la_bypass_2020.pdf ，2026-12-25 抓取。

While the main 40 MGD bypass system was being constructed a 20-foot suction pit was excavated over the 35-foot deep sewer on Avenue 19 to stage Flygt 3531, 335HP, 24-inch electric submersible sewage pumps. The priming system is powered by a diesel air compressor, and Godwin GHPU90 power packs drive the submersible pumps. This solution allowed Xylem to install a 24 MGD pumping system in a small working area.

The 40 MGD bypass system consisted of four Flygt 3531 electric submersible sewage pumps. Two pumps were primary and two pumps were dedicated standby. Due to the space constraints, the Xylem team staged the pumps in an alternating pattern, making the first and third pumps the primary pumps and the second and fourth pumps the standby pumps. Warren said the unorthodox solution worked well to ensure proper flow was maintained.

Four 2,500-foot lines of 24-inch HDPE pipe run from each pump to an alternate sewer trunk line called the Northeast Interceptor Sewer. Burying the pipe under the street ensured that traffic flow along Avenue 19 is not impeded.

In order to meet fluctuating flow conditions and address ragging concerns, the Xylem team opted to mount the Flygt 3531 pumps on a slide rail system typically used in permanent pump system designs. In a standard bypass scenario, a special crane must be used to pull the piping and the pump at the same time.

“Using a slide rail system was safer and easier,” said Warren.

Each pump is fitted with a Godwin variable frequency drive (VFD) to optimize energy consumption and allow the pumps to automatically start and stop to maintain a consistent sewer level. Each VFD was networked together so that they all could be controlled by a Godwin Advanced Remote Monitoring control panel. The wireless technology provides remote monitoring and enabled control of the pump from any smartphone, tablet or desktop computer. The control panel also provided clog detection. When a pump started to clog, the pump’s motor amps would rise and the flow would drop. The system would then alert pump watch personnel who addressed the clog by following a step-by-step plan of backflushing the pump.