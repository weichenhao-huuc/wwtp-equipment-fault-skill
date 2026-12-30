# REGAL 210/220/250/2101 系列气体加氯机安装、操作与维护手册摘录（英文原版）

- 文档：`Instruction Bulletin 1211 - REGAL Gas Chlorinator, Sulphonator, and Ammoniator Systems`（封面标题 `REGAL Gas Chlorinator, Sulphonator, and Ammoniator Systems`；PDF 元数据标题 `Bulletin 1211 rev 8/2003`）
- 原厂/品牌：Chlorinators Incorporated（REGAL），1044 SE Dixie Cutoff Road, Stuart, Florida 34994 USA
- 文档信息：文档号 `Instruction Bulletin 1211`；版次 `rev 8/2003`；英文；PDF 共 60 页（本摘录引用 PDF p1、p3、p6、p13–15）
- 官方页面：https://regalchlorinators.com/product-literature/
- 官方 PDF 直链：https://regalchlorinators.com/literature/25989528/?tmstv=1798578390
- 摘录日期：2026-12-30
- 来源性质：Chlorinators Incorporated 官网 regalchlorinators.com 公开下载的原厂完整英文 Instruction Bulletin PDF（`official_pdf`）。
- 说明：本文件只摘录项目引用的条文与第 4 章原文，非全文；quote 一律取本文件英文原文，`validate.py` 校验 quote 以本文件原文去空白后子串匹配。第 4 章为分条叙述式 Troubleshooting Hints（每个故障现象下按编号 4.x.y 给出原因与处置），不是三列表格；本线按“每条编号对应一个可核对原因/处置”抽取，不把叙述改写为原文表格。
- 覆盖边界：只收 **REGAL Gas Chlorinator（气体加氯机）** 型号 210、210-1、220、220-1、250、250-1、2101；同一手册还列 Sulphonator 710/710-1/720/720-1/750/750-1 与 Ammoniator 310/310-1，其专属内容不并入本线，不把手册中氨/二氧化硫相关说明当作氯气加氯机原因。不并入次氯酸钠发生器、二氧化氯发生器、臭氧发生器、UV、计量泵、一体化加药装置、干粉投加、成品次氯酸钠投加系统、氯瓶、蒸发器、中和塔、泄漏检测仪、余氯仪、独立控制柜或独立水射器管路；只收手册所列加氯机本体及其整机组成（真空调节器、安全切断/进口阀、真空/供给指示、流量计/计量管与调节阀、选配远程计量面板、带止回阀的水射器/扩散器及其接口；氯瓶/容器/汇流排及外部供水、投加点管路不作为本线设备本体）。
- 主源选择理由：REGAL 210/220/250/2101 为具名厂家完整原厂 PDF（60 页），含安装/启动/停机/故障排查/检修/备件；第 4.1–4.7 节完整覆盖 7 类故障现象和 17 个可逐条核对的原因/处置。虽然原文为分条叙述而非表格，但每条编号均有明确原因与处置，可按 cause_key `4.1-r1`–`4.7-r1` 逐条引用；检索到的 ProMinent Chlorinser 未取得含完整故障表的真空加氯机 IOM，Lutz-Jesco C 2526 与 W&T V2000 的完整官方 PDF 未取得可核对全文，故本轮主源只选 REGAL，不与未取得全文的手册拼版。

## 1. 用途、原理与成套组成（PDF p1、p6）

- 封面型号范围原文（p1）：`Chlorinator Models 210, 210-1, 220, 220-1, 250, 250-1 and 2101`
- 系统形式原文（p6）：`REGAL Gas Feed Systems are vacuum operated solution feed types designed for mounting directly to the cylinder valve of a 150 lb. cylinder or, to the top valve of a one ton container using a REGAL TAY-200 ton container adapter assembly or, to the valve of an approved gas manifold.`
- 瓶阀连接与密封原文（p6）：`The vacuum regulator mounts to the valve by means of a positive, heavy duty yoke clamp and is sealed against leakage by a lead gasket.`
- 真空调节器功能原文（p6）：`The vacuum regulator has a built-in spring opposed diaphragm regulator and safety shut-off valve to maintain the proper operating vacuum levels in the system. Gas feed rate is manually adjusted.`
- 水射器与止回阀原文（p6）：`A highly efficient water powered, vacuum producing ejector is close coupled with the solution diffuser in systems to 500 PPD. Above 500 PPD, the solution diffuser is by others. All REGAL ejectors contain a back flow check valve.`
- 标准系统组成原文（p6）：`The standard system package includes: 1. The vacuum regulator with built-in vent. 2. The ejector assembly with back flow check valve, nozzle, and diffuser (when supplied). 3. The remote metering panel assembly with manual rate adjustment valve (ONLY ON SYSTEMS REQUIRING REMOTE METERING PANEL ASSEMBLIES). 4. Standard accessories and spare parts.`
- 进口气量/压力边界：手册零件表按 100、250、500、1000/2000 PPD 等容量列出不同部件图（p5），未给出 210/210-1/220/220-1/250/250-1/2101 型号代码与上述容量的逐一映射；不据此推算某型号容量。手册仅给出氯瓶/容器存放使用环境经验值 `50° F minimum`（p6，氯和氨），不把它写成加氯机本体允许环境温度，也不套用其他品牌阈值。

## 2. 安全与人员要求（PDF p1、p3、p13–15）

- 人员资格原文（p1）：`Maintenance on REGAL Systems and System Components should be performed by competent personnel familiar with this type of equipment, such as authorized REGAL dealers or Chlorinators.`
- 禁止误用气体原文（p1）：`This equipment is suitable for use only with the gases specified (DETERMINED BY THE SYSTEM OR SYSTEM COMPONENTS MODEL AND/OR PART NUMBER). DO NOT USE THIS EQUIPMENT WITH OTHER GASES.`
- 拆解前抽空原文（p1）：`This equipment may contain liquid or gas under high pressure. To prevent injury and/or equipment damage, close the supply cylinder/container valve(s) completely, and evacuate the complete system before disconnecting the gas supply or disassembling the units.`
- 每日查漏与立即处理原文（p1）：`Check for gas leaks daily. At the first indication of a leak or malfunction, shut off the gas supply and correct immediately. Chlorine, Sulfur Dioxide and Ammonia gas leaks MUST be corrected immediately upon detection as leaks ALWAYS get progressively worse.`
- 即使流量为零仍可能有液氯原文（p1、p15）：`Even if the Chlorine, Sulfur Dioxide, or Ammonia feed drops to zero as evidenced by the position of the ball float in the metering tube and/or a recessed status indicator pin and, even if the supply container(s) appear to be empty, SOME LIQUID CHEMICAL MAY STILL BE PRESENT. NEVER disconnect the chlorinator, sulphonator, or ammoniator vacuum regulator(s) from the cylinder/container/manifold valve(s) until ALL cylinder/container/manifold valves are FULLY CLOSED or a highly dangerous chemical leak causing severe injuries or death could occur.`
- 安全装备与监护原文（p3）：`Whether it is required or not, a gas mask (PRESSURE DEMAND TYPE AIR PACK) should be available in the immediate area of the gas feed equipment, and all operating personnel should be properly trained in its use. OPERATORS SHOULD NOT ENTER AREAS WHERE CHLORINE EXISTS, UNESCORTED.`
- 致命性与同伴观察原文（p3）：`Chlorine, Sulfur Dioxide, and Ammonia gas or the fumes from Chlorine, Sulfur Dioxide, and Ammonia solutions can be lethal in large enough doses. Always have a coworker observe from a safe location when you are working on any part or component of the gas feed system.`
- 通风与皮肤接触原文（p3）：`Avoid breathing the gas fumes of Chlorine, Sulfur Dioxide, and Ammonia solutions and AVOID contact with your skin. Work only in a well ventilated area.`
- 作业前关阀确认未冻结原文（p3）：`Before working on the gas feed system, make certain that the cylinder/container/manifold valve(s) are shut off. If the cylinder/container/manifold valve(s) seem to be shut off, open them one quarter turn, and immediately close them again to make certain they are not frozen in the open position. If you cannot turn the valve(s) in either direction, ALWAYS ASSUME THEY ARE OPEN, and call your chemical supplier.`
- 扳手限制原文（p3）：`Do not use wrenches larger than the standard cylinder/container wrench (approximately 8˝ long) and DO NOT hit the wrench with a heavy object to open or close the valve.`
- 铅垫片原文（p3）：`Do not reuse lead gaskets. They may not seal properly thereby permitting the release of gas.`；`Use only lead gaskets. Other types may contract with temperature variations resulting in the escape of gas.`
- 调节阀不是切断阀原文（p3）：`The rate valve IS NOT a shut-off valve. To shut off the gas supply, CLOSE THE CYLINDER/CONTAINER/MANIFOLD VALVE(S).`
- 第 4 章开头检修前提原文（p13）：`IMPORTANT: BEFORE PROCEEDING, READ THE “PRECAUTIONS FOR PERSONAL AND SYSTEM PROTECTION” AT THE FRONT OF THIS MANUAL.`

## 3. 故障排查第 4 章原文（PDF p13–15，逐页照录）


### PDF p13 原文

```text
13
 
This section covers all phases of service on REGAL Gas Feed 
Systems. Normally it is not necessary to completely disassemble 
the systems components unless it is to be cleaned throughout, 
or has been severely flooded. DO NOT DISASSEMBLE THE 
UNITS MERELY FOR THE SAKE OF DISASSEMBLY. 
 
All units have been factory tested and are in A1 condition when 
they are shipped. This text describes some of the things that 
can cause a REGAL gas feed system to stop working. Read it 
carefully and find out what the problem is, before attempting to 
correct it. 
 
REGAL Gas Feed Systems will require minimum service if 
operated with reasonable care. Problems which could arise 
are listed below. 
 
IMPORTANT: BEFORE PROCEEDING, READ THE “PRECAUTIONS 
FOR PERSONAL AND SYSTEM PROTECTION” AT THE 
FRONT OF THIS MANUAL. 
 
 
4.1 GAS PRESSURE LEAK 
 
There are four possible points of gas pressure leaks. These are 
rare, but if a gas leak is detected, it should be immediately 
located and stopped. Even small leaks can create a safety 
hazard and cause serious corrosion to equipment in the area. 
 
4.1.1
Cylinder/container/manifold valve packing. 
 
The cylinder/container/manifold valves are high 
quality valves designed specifically for the gas 
service intended. Chemical suppliers should service 
these valves at each filling, and leakage at this 
point is unusual. Should a leak develop, tighten 
the valve packing nut without exerting excessive 
force. If this does not eliminate the leak, close the 
valve and call the chemical supplier. 
 
4.1.2
The lead gasket seal between the vacuum 
regulators and the cylinder/container/manifold valves. 
 
A leak at this point could be caused by reusing a 
lead gasket, by dirt on the gasket surfaces, 
under or over tight connections, or by installation 
without a gasket, or the use of a “fiber” type 
gasket instead of lead. ALWAYS USE A NEW 
LEAD GASKET. Make certain the gasket and 
gasket surfaces are clean and smooth. Tighten 
clamps, but not excessively. 
 
 
 
 
 
4.1.3. Safety shut off inlet valve plug and seat – VENTING 
(Photo 5.14 & 5.15). 
 
Gas leaking out of the vent is an indication of a 
leak at the inlet valve plug and seat. The usual 
cause is dirt on the valve seat. Test to make certain 
the problem is a leak at this point. 
 
a. Shut off water supply to ejector assembly. 
 
b. Submerge the end of the vent tubing in a glass 
of water. Continuous bubbling is an indication 
of a gas leak. 
 
c. Before removing the unit from the cylinder/ 
container/manifold, close the cylinder/ 
container/manifold valve, turn on the water 
supply, and allow the vacuum regulator to 
operate until the metering ball or float drops to 
the bottom (ZERO). 
 
NOTE: A gas leak around the S-404 and S-406 o-rings could 
also result in a vent leak. 
 
 
4.1.4
Vacuum regulator adapter face seal S-404. Gas 
leaking out between the back body and the yoke 
assembly usually indicates a leak at the o-ring seal 
between the inlet valve capsule and the inlet adapter. 
The usual causes are listed below. See Section 5.12. 
 
a. Improper tightening of the inlet valve capsule 
after disassembly. 
 
b. Dirt or impurities on the o-ring or sealing 
surfaces. 
 
c. A leak around the S-404 and S-413 o-rings 
could result in a gas leak between the yoke 
body bar and the back body. 
 
4.2 LOSS OF GAS FEED 
 
4.2.1
No vacuum. This can readily be checked by removing 
the gas line at the ejector vacuum inlet and holding 
your finger or hand over the opening. Suitable 
vacuum will exert a strong pull. If there is no vacuum, 
the ejector nozzle may be plugged. Refer to 
Section 5.6 or 5.7. 
 
4.2.2
Insufficient water pressure to operate the ejector. 
This can be readily checked as in 4.2.1 above. 
 
4.2.3
No gas supply. This should be obvious. When the gas 
supply becomes empty, the metering ball or float 
will not indicate above zero gas feed rate, and the 
supply indicator pin will be below the vacuum 
regulator face. 
 
4.2.4
Plugged inlet filter. Dirt from the cylinder/container 
may completely plug the high efficiency, porous 
filter. The filter may be removed for inspection and 
cleaning. See Section 5.11, “Cleaning Safety Shut-Off 
Valve and Seat.” 
 
4.2.5
Poor air circulation around the cylinder/container 
resulting in low cylinder/container pressure and 
possible frost build-up. 
 
 
 
 
 
 4.0 TROUBLESHOOTING HINTS
 
 GENERAL 
 
Care and Maintenance of your 
REGAL Gas Feed System
```

### PDF p14 原文

```text
4.3 STICKY BALL IN METER TUBE 
 
4.3.1
Deposits 
 
a. The gas may contain traces of organic 
compounds which deposit on the ball or float or 
the inside of the glass tube. This deposit is 
often sticky, causing the ball or float to adhere 
to the surface of the glass, resulting in erratic 
operation. When this occurs, it is necessary to 
remove the flow meter tube assembly from the 
unit for cleaning. The cleaning procedure is 
outlined in Section 5.8, 5.9 or 5.10. 
 
b. The frequency of cleaning depends on a 
number of factors – notably the quality of the 
chemical and the operating temperature of the 
installation. 
 
4.3.2
Moisture in the system. 
 
a. In the normal course of operation, moisture 
should not be present. However, it is possible 
when changing cylinders or containers, that 
very moist air could be drawn into the inlet 
or the vacuum regulators. This can cause 
the metering ball or float to become “sticky” 
particularly at the bottom (small end) of the tube. 
 
b. If the vacuum regulator has been previously 
“flooded” (See Section 4.4) it is possible that all 
moisture has not been removed from all gas 
passageways in the system. 
 
c. A severe vacuum leak can allow moist air to 
enter the system (See Section 4.4). 
 
4.4 WATER IN SYSTEM COMPONENTS - 
“FLOODING” 
 
4.4.1
During normal operation, vacuum is drawing gas 
through the system and water cannot enter. When the 
system is shut down and vacuum is lost, water is 
prevented from backing up by the check valve in the 
ejector assembly. Any water observed in the metering 
tube or any other system component indicates a 
failure of the check valve. If the check valve has failed: 
 
a. Close the cylinder/container/manifold valve the 
vacuum regulator is attached to. 
 
b. Shut off the water supply to the ejector and the 
water in the main, so there is no pressure in the 
ejector piping. 
 
c. Remove the vacuum tubing or piping from the 
ejector and follow instructions for “Cleaning and 
Replacing the Ejector Check Valve,” Section 
5.1, 5.2, 5.3, 5.4 or 5.5. 
 
d. Remove the vacuum regulator from the 
cylinder/container/manifold valve. Carefully 
follow instructions in Section 5.12 to be sure 
all moisture is removed from ALL system 
components prior to reassemble and start-up. 
 
e. If the system is using a remote metering panel 
assembly, remove the metering tube and follow 
instructions in Section 5.8, 5.9 or 5.10 
“Cleaning Metering Tube.” 
 
 
 
4.5 VACUUM LEAKS 
 
4.5.1
For best operation, all parts of the system should 
be airtight, since vacuum leaks will permit air to 
enter. All units are vacuum tested at the factory 
prior to shipment, so a vacuum leak in a new unit 
is unlikely. Furthermore, it is very unusual for leaks 
to develop during operation unless the unit has 
been disassembled or physically damaged. 
 
4.5.2
A simple test determines whether the system is 
free of vacuum leaks: 
 
a. Operate the system at an arbitrary gas feed setting. 
 
b. Shut off the cylinder/container/manifold valve 
that the vacuum regulator is attached to. IT IS 
ASSUMED THAT IT WILL SHUT TIGHTLY. A 
defective valve will give erroneous results. 
 
c. The float or ball in the metering tube should drop 
to zero. This may take a minute or two depending 
upon capacity. If the ball or float does not drop to 
the bottom, this indicates a vacuum leak at some 
point in the system, usually between the vacuum 
regulator inlet and the metering tube. 
 
d. When the ball or float drops to zero, shut off the 
ejector water supply. Note that the indicator pin 
in the center of the vacuum regulator body is 
recessed below the surface of the body, indicating 
an “out of gas” condition. With a perfectly tight 
system, this condition will remain. Usually a 5 to 
10 minute check is all that is needed. If a leak 
exists in the system, the diaphragm assembly 
will move forward causing the indicator pin to 
reset with the tip protruding slightly. 
 
4.5.3
The most common cause of vacuum leaks is 
improper assembly of the system components 
after they have been taken apart for servicing. 
 
4.5.4
The most common points of leakage are: 
 
a. Gas metering tube seals (o-rings or gaskets). 
Check to make sure the meter tube o-rings or 
gaskets are in good condition and properly 
installed. Metering tube gaskets can be reused, 
but they should be turned over. 
 
b. Rate valve o-rings. Rate valve o-rings may 
become worn. Fouling of the surfaces might 
cause abrasion of the o-ring surface. Check 
and replace as necessary. 
 
c. Sealing surface at main diaphragm. An 
imperfection or a speck of dirt on this surface 
during reassembly may cause a leak, but 
REGAL’s unique use of a compression sealing 
o-ring makes this unlikely. 
 
d. Vacuum connections. Check all vacuum tubing 
and piping for leaks and cracks. On 1000/2000 
PPD systems, make sure all union o-rings are 
in place. 
 
e. Other possible, but less common points of leakage: 
 
1. O-ring in connecting passage of bodies. 
 
2. O-ring at inlet capsule. 
 
3. Vent seal on diaphragm plate. 
 
4. Back body inlet seal. 
 
5. Diaphragm plate seal. 
14
```

### PDF p15 原文

```text
15
4.6 FAILURE TO REPEAT SET FEED RATE 
 
4.6.1
On start-up, a system with a dirty meter tube or rate 
adjustment valve may not repeat. This is particularly 
true of low capacity systems of 10 PPD or less. 
Correction of this situation can be accomplished by: 
 
a. Cleaning the rate adjustment valve as outlined 
in Section 5.8, 5.9 or 5.10. 
 
b. Cleaning the metering tube as outlined in 
Section 5.8, 5.9 or 5.10. The frequency of 
cleaning depends on the quality of the gas 
chemical being used. 
 
4.6.2
Failure to repeat may also occur if any of the system 
components have been flooded and moisture 
remains in the metering and rate adjustment area. 
 
4.7 ICING OF THE METERING TUBE—LIQUID 
 
4.7.1
If ice is observed forming on the metering tube 
assembly, it is a definite indication that LIQUID 
chemical has entered the vacuum regulator from 
the source of supply. While this is extremely rare, 
our experience has shown that suppliers have 
been known to overfill cylinders/containers from 
time to time. Also, if the cylinders are tipped over 
while the vacuum regulator is attached and operating, 
liquid could be drawn into the system. 
 
If manifold assemblies are being used, make sure 
the manifold contains a suitable liquid trap (drip leg) 
with an appropriate (WORKING) heater installed. 
 
4.7.2
If the system has been subjected to liquid chemical, 
do the following: 
 
IMPORTANT: Before proceeding, read the “Precautions for 
Personal and System Protection” at the front of this manual. 
 
 
a. Shut off the cylinder/container/manifold valves. 
 
b. Leave the ejector running and developing a 
vacuum in the system. 
 
c. Remove the vacuum regulator from the 
cylinder/container/manifold valve. 
 
d. Quickly remove the vacuum tubing from the 
vacuum regulator and observe that the supply 
indicator is above the surface. 
 
e. Reconnect the vacuum tubing or piping and 
open the rate adjustment valve to maximum. 
The system will now draw air into the vacuum 
regulator inlet, vaporizing any remaining liquid. 
Allow the system to draw air for several minutes. 
 
f.
Shut off the ejector. 
 
g. Either OUTDOORS OR IN A WELL VENTILATED 
ROOM, follow instructions in Section 5.12, titled 
“Disassembly of vacuum regulator body.” Clean 
all parts with denatured alcohol, and replace any 
parts that show signs of liquid chemical attack. 
 
h. Reassemble and follow start-up procedure in 
Section 2.0. 
 
 
 
PREVENTIVE MAINTENANCE SCHEDULE 
REGAL SYSTEMS AND SYSTEM COMPONENTS 
 
The best, most cost effective, and easiest way to assure that 
your gas feed system and equipment will provide continuous, 
dependable, trouble free operation, is to establish a PREVENTIVE 
MAINTENANCE SCHEDULE. This will assure minimum 
unscheduled down time. The maintenance schedule should be 
in writing and include as a minimum, the date of installation, the 
scheduled date of maintenance, the actual date the maintenance 
was performed, the parts used, and any applicable notes. 
 
All REGAL products are engineered for easy maintenance and 
this manual provides step by step procedures to properly service 
and maintain each component within the system. It is your (the 
customer’s) responsibility to establish and undertake a 
SCHEDULED MAINTENANCE PROGRAM. 
 
To support this program, we have available a variety of 
“REPAIR KITS” containing the parts we feel you may need for 
minor emergency repairs. We recommend that these kits be 
available in your stock at all times. When this kit, or any parts 
are used, the kit should be replaced immediately. This manual 
contains complete parts lists for each system component. As 
such, you can order and stock additional parts as deemed 
necessary. 
 
AT A MINIMUM, THIS EQUIPMENT SHOULD RECEIVE 
SCHEDULED MAINTENANCE AT LEAST ONCE A YEAR. 
Depending on the installation, application, location of 
components, quality of gas, etc., this equipment may need 
scheduled maintenance more than once a year. This is 
something that needs to be determined on a job by job basis. 
 
Spare parts and/or repair kits may be ordered directly from the 
company who supplied your equipment, or they may be 
ordered directly from our inventory in Stuart, Florida. 
 
 
IMPORTANT: Maintenance on REGAL Systems or System 
Components should be performed by competent personnel 
familiar with this type of equipment such as authorized REGAL 
Dealers or Chlorinators themselves. 
 
 
WARNING: Even if the gas feed rate drops to zero as 
evidenced by the position of the ball or float in the metering 
tube and/or the supply indicator pin is below the surface of the 
head, and even if the supply container appears empty, SOME 
LIQUID CHEMICAL MAY STILL BE PRESENT. 
 
NEVER disconnect the vacuum regulator from the cylinder/ 
container/manifold valve until ALL cylinder/container/manifold 
valves are FULLY CLOSED or a highly dangerous chemical 
leak causing sever injuries or death could occur. 
 
 
 
 
 
 
 
 
 
 
 
 5.0 SERVICE/DISASSEMBLY
```
