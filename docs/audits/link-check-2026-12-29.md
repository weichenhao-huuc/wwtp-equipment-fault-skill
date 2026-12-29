# 来源链接巡检报告（2026-12-29）

- 执行时间：2026-12-29 21:04:20 中国标准时间
- 清单：`references/provenance.yaml`（71 份手册摘录、389 篇案例）；来源 URL 去重后 **572** 条
- 方法：Python urllib；并发 12，超时 10s，浏览器 UA；HEAD 优先，对 400/401/403/405/406/501 自动退回 GET（`Range: bytes=0-2047`）；不登录、不执行 JS。
- 口径：2xx=执行时可访问；404/410=执行时明确失效；401/403/405/406/412/419/429/468=站点限制自动访问、需登录或人机校验（412/419/468 多为站点反爬/会话校验）；5xx/超时/DNS/TLS=执行时服务端或网络问题。**单次巡检只代表执行时网络环境，不直接判定来源内容失效或真伪，也不替代内容逐条复核。**

## 汇总

| 结果 | 数量 | 占比 |
|---|---:|---:|
| 可访问（2xx） | 413 | 72.2% |
| 受限/需登录/拒自动访问（401/403/405/406/412/419/429/468） | 77 | 13.5% |
| 明确失效（404/410） | 12 | 2.1% |
| 服务端错误（5xx） | 8 | 1.4% |
| 超时/网络/DNS/TLS 错误 | 62 | 10.8% |

| 来源层级 | 合计 | 2xx | 受限 | 404/410 | 其他失败 |
|---|---:|---:|---:|---:|---:|
| official_pdf | 43 | 33 | 0 | 5 | 5 |
| official_web | 9 | 9 | 0 | 0 | 0 |
| journal_article | 176 | 107 | 36 | 0 | 33 |
| official_public | 110 | 98 | 4 | 1 | 7 |
| manufacturer_article | 93 | 70 | 4 | 4 | 15 |
| industry_media | 57 | 37 | 10 | 2 | 8 |
| community_ugc | 1 | 1 | 0 | 0 | 0 |
| third_party_copy | 83 | 58 | 23 | 0 | 2 |

## 需人工复核：明确失效（404/410）

| URL | 层级 | HTTP / 说明 | 引用 |
|---|---|---|---|
| http://xzramsey.com/articleList/14.html | official_pdf | 404  | manual:screw-conveyor-ls-ramsey |
| http://yjj.shenyang.gov.cn/html/YJGLJ/155304363988669/155304363988669/160931316803186/6398866919332271.html | official_public | 404 redirect→https://yjj.shenyang.gov.cn/html/YJGLJ/155304363988669/155304363988669/160931316803186/6398866919332271.html | case:shenyang-xinwuai-pump-station-closed-gate-2017 |
| https://api.grundfos.com/literature/Grundfosliterature-5616518.pdf | official_pdf | 404  | manual:dosing-pump-grundfos-dda |
| https://edge.sitecorecloud.io/nationaloilc616-novinc-qa-27ab/media/-/media/nov/files/products/caps/fluid-motion-solutions/fluid-motion-solutions-service-and-aftermarket-offerings/certified-vibration-analysis-case-study.pdf | manufacturer_article | 404  | case:nov-blue-plains-chemineer-23gtp15-structure-vibration-2022 |
| https://live-commerce-proxy-e2e-sales.ksb.com/rest/v2/ksb/users/anonymous/odata/disfile?application=PDF&documentType=YTO&documentNumber=2563.81&documentPart=ZH&documentVersion=18&checksum=aad76574888418a2030c302395503e687499240d167516d896bc36425577ee1f&extension=PDF&mimetype=application/pdf&obsolete=true | official_pdf | 404  | manual:ksb-amarex-n |
| https://live-commerce-proxy-e2e-sales.ksb.com/rest/v2/ksb/users/anonymous/odata/disfile?application=PDF&documentType=YTO&documentNumber=2563.86&documentPart=ZH&documentVersion=06&checksum=95bd3a455a453b519c37378cf3a73e124b220067abb8adf02baf894475557c69&extension=PDF&mimetype=application/pdf&obsolete=true | official_pdf | 404  | manual:ksb-amarex-ns |
| https://live-commerce-proxy-e2e-sales.ksb.com/rest/v2/ksb/users/anonymous/odata/disfile?documentNumber=1592.82&documentPart=EN&documentVersion=17&checksum=21cc7a744a11ccd6fcc7e6648034fea1db8712f2b0a1c8c42c5c241fd6056e4e&salesOrg=5099&documentType=YTO&extension=PDF | official_pdf | 404  | manual:mixer-ksb-amamix |
| https://m.weibo.cn/detail/5379318973992276 | industry_media | 404  | case:keqiao-zhanglou-pump-station-power-outage-2026 |
| https://www.kaopu369.com/6495.html | manufacturer_article | 404 redirect→https://kaopu369.com/6495.html | case:kaopu-bkw-2026 |
| https://www.mycoal.cn/news/202508/1095605.html | industry_media | 404  | case:dongtan-east-belt-idler-retrofit-2025 |
| https://www.njbyg.com/news/2919.html | manufacturer_article | 404 redirect→https://www.njbyg.com/404.html | case:nanjing-flygt-2021 |
| https://www.sulzer.com/en/shared/case-studies | manufacturer_article | 404 redirect→https://www.sulzer.com/shared/system/404-error?item=%2fshared%2fcase-studies+(route%3a+%7b*pathInfo%7d)&user=extranet%5cAnonymous&site=global | case:sulzer-xfp-downtime-contrablock-2025 |

## 站点访问受限/需登录/人机校验

| URL | 层级 | HTTP / 说明 | 引用 |
|---|---|---|---|
| http://lib.cqvip.com/Qikan/Article/Detail?id=1001066389 | journal_article | 412  | case:jiangmen-wenchangsha-mixer-seal-bearing-2004 |
| http://lib.cqvip.com/Qikan/Article/Detail?id=21209512 | journal_article | 412  | case:daqing-acrylic-filter-press-hydraulic-2006 |
| http://lib.cqvip.com/Qikan/Article/Detail?id=22823661 | journal_article | 412  | case:sulzer-jiangxinzhou-rw6553-propeller-break-2006 |
| http://lib.cqvip.com/Qikan/Article/Detail?id=23994935 | journal_article | 412  | case:lv-wei-shaftless-screw-idle-wear-2007 |
| http://lib.cqvip.com/Qikan/Article/Detail?id=30761320 | journal_article | 412  | case:zhikai-chinalco-lw530-separation-2009 |
| http://lib.cqvip.com/Qikan/Article/Detail?id=3226339 | journal_article | 412  | case:wusong-wwtp-screw-pump-1998 |
| http://lib.cqvip.com/Qikan/Article/Detail?id=35032524 | journal_article | 412  | case:fsr-daqing-jas145-cooling-2010 |
| http://lib.cqvip.com/Qikan/Article/Detail?id=36358599 | journal_article | 412  | case:qiantang-wwtp-screw-pump-pressure-2011 |
| http://lib.cqvip.com/Qikan/Article/Detail?id=36660124 | journal_article | 412  | case:lanzhou-petrochemical-wwtp-centrifuge-instrument-faults-2010 |
| http://lib.cqvip.com/Qikan/Article/Detail?id=38573892 | journal_article | 412  | case:zhikai-jinzhou-lw355-soft-joint-2011 |
| http://lib.cqvip.com/Qikan/Article/Detail?id=40720784 | journal_article | 412  | case:shaoxing-wwtp-imported-mixer-stator-overtemp-2012 |
| http://lib.cqvip.com/Qikan/Article/Detail?id=46591778 | journal_article | 412  | case:jiulishan-coal-prep-plate-break-2006<br>case:tianhong-coking-plate-leak-2008 |
| http://lib.cqvip.com/Qikan/Article/Detail?id=49273825 | journal_article | 412  | case:shaoxing-centrifuge-retrofit-2014 |
| http://lib.cqvip.com/Qikan/Article/Detail?id=664966018 | manufacturer_article | 412  | case:meishan-sc303-screw-press-2016 |
| http://lib.cqvip.com/Qikan/Article/Detail?id=665883230 | journal_article | 412  | case:nanchang-metro-submersible-pump-faults-2015 |
| http://lib.cqvip.com/Qikan/Article/Detail?id=669051152 | journal_article | 412  | case:shaoxing-wwtp-truss-suction-dredger-upgrade-2016 |
| http://lib.cqvip.com/Qikan/Article/Detail?id=669976386 | journal_article | 412  | case:baode-coal-prep-andritz-filter-press-2016 |
| http://lib.cqvip.com/Qikan/Article/Detail?id=672399206 | journal_article | 412  | case:zhikai-jianghan-lw450-clearance-vibration-2017 |
| http://lib.cqvip.com/Qikan/Article/Detail?id=675278276 | journal_article | 412  | case:zhongtai-coking-quick-open-filter-press-2018 |
| http://lib.cqvip.com/Qikan/Article/Detail?id=7001860679 | journal_article | 412  | case:ningbo-zhongjin-petrochemical-decanter-2019 |
| http://lib.cqvip.com/Qikan/Article/Detail?id=7104307028 | journal_article | 412  | case:zhikai-lianyungang-lw760-bearing-noise-2021 |
| http://lib.cqvip.com/Qikan/Article/Detail?id=7388081 | journal_article | 412  | case:chengzhuang-coal-prep-beam-bend-2003 |
| http://m.qikan.cqvip.com/Article/ArticleDetail?id=7105820268 | journal_article | 412  | case:tongling-copper-sulfuric-cooling-tower-drift-2021 |
| http://qikan.cqvip.com/Qikan/Article/Detail?id=10572937 | journal_article | 412  | case:zhongyuan-dahua-bird-sc4-01-faults-2004 |
| http://www.jiangsuwljx.com | third_party_copy | 429  | manual:penstock-weilian-qld |
| https://img51.a-bm.cn/5/20130828/635133059857763321579.pdf | third_party_copy | 403  | manual:decanter-fudi |
| https://img64.bf35.com/5/20140305/635296266294198421508.pdf | third_party_copy | 403  | case:wang-youjun |
| https://indtechcase.jgcm.ac.cn/article/pdf/first/e4fd175d-a4cf-4889-a535-4c1ad27f7dda.pdf | official_public | 403  | case:hu-kai-2025 |
| https://manuals.plus/m/024c41851dcd1b610b9ee54dff8a4dfc01bb89228c1e7d4beab96704013491ca_optim.pdf | third_party_copy | 403 redirect→https://manuals.plus/m/024c41851dcd1b610b9ee54dff8a4dfc01bb89228c1e7d4beab96704013491ca | manual:belt-filter-teio-zdy |
| https://manuals.plus/teio/zdy-type-light-belt-filter-press-manual | third_party_copy | 403  | manual:belt-filter-teio-zdy |
| https://manualzz.com/doc/10412956/marley-nc-%E9%92%A2%E7%BB%93%E6%9E%84%E5%86%B7%E5%8D%B4%E5%A1%94-%E5%86%B7%E5%8D%B4%E5%A1%94-%E7%94%A8%E6%88%B7%E6%89%8B%E5%86%8C | third_party_copy | 403  | manual:cooling-tower-marley-nc |
| https://mollmotor.at/klaeranlage-tulln-37-kw-hochwasserpumpe-erfolgreich-instandgesetzt/ | manufacturer_article | 403  | case:tulln-wwtp-highwater-pump-2026 |
| https://pdfcoffee.com/failure-analisys-pdf-free.html | third_party_copy | 403  | case:petrorabigh-cooling-tower-gearbox-2010 |
| https://sci-hub.st/downloads/2020-07-26/c4/johnson1992.pdf | journal_article | 403  | case:skinner-belt-filter-1992 |
| https://sx.qianlima.com/zbcontent-588267942.html | third_party_copy | 419  | case:xi-feng-hang-2026 |
| https://www.a-bm.cn/st17777/DownLoadFile_7359_F.html | third_party_copy | 403 redirect→https://img51.a-bm.cn/5/20130828/635133059857763321579.pdf | manual:decanter-fudi |
| https://www.cechina.cn/upload/article//18c10868-1f11-4f43-99c2-e46745dbddeb.pdf | industry_media | 468  | case:leigang-sinter-conveyor-wear-2008 |
| https://www.chinaqikan.com/thesis/view/1569596482 | journal_article | 429  | case:xian-14th-reclaimed-water-plant-screw-press-clog-2025 |
| https://www.chinaqikan.com/thesis/view/2502856 | third_party_copy | 429  | case:huangling-hr280-oil-leak-2019 |
| https://www.chinaqikan.com/thesis/view/2743554 | third_party_copy | 429  | case:dongguan-fifth-waterworks-timer-relay-2015 |
| https://www.chinaqikan.com/thesis/view/2963477 | journal_article | 429  | case:offshore-115-dehydration-screw-pump-bearing-seal-2018 |
| https://www.chinaqikan.com/thesis/view/4095278 | third_party_copy | 429  | case:longgang-6-takeup-misalignment-2018 |
| https://www.chinaqikan.com/thesis/view/5139700 | journal_article | 429  | case:netzsch-nemo-steel-wwtp-vfd-overcurrent-2021 |
| https://www.chinaqikan.com/thesis/view/5325490 | third_party_copy | 429  | case:shi-yong-2021 |
| https://www.chinaqikan.com/thesis/view/5429153 | journal_article | 429  | case:yang-honghui-2021 |
| https://www.chinaqikan.com/thesis/view/5470029 | journal_article | 429  | case:huaneng-jingyuan-coal-conveyor-slip-2021 |
| https://www.chinaqikan.com/thesis/view/5702906 | third_party_copy | 429  | case:leizhou-1000mw-hydraulic-check-butterfly-valve-2021 |
| https://www.chinaqikan.com/thesis/view/6077752 | journal_article | 429  | case:shenhua-coal-liquefaction-andritz-filter-press-2022 |
| https://www.chinaqikan.com/thesis/view/6542446 | third_party_copy | 429  | case:tangxia-wwtp-aeration-retrofit-2022 |
| https://www.chinaqikan.com/thesis/view/7269337 | third_party_copy | 429  | case:wuhu-haichuang-flyash-lw580-feedpipe-2023 |
| https://www.chinaqikan.com/thesis/view/7564199 | journal_article | 429  | case:taishan-crf-pump-overload-2023 |
| https://www.chinaqikan.com/thesis/view/7764700 | third_party_copy | 429  | case:yuan-bao-guo-2023 |
| https://www.chinaqikan.com/thesis/view/7862727 | journal_article | 429  | case:xinfeng-no2-wwtp-flowmaker-reverse-2023 |
| https://www.chinaqikan.com/thesis/view/8220279 | journal_article | 429  | case:yuanjiacun-vpa2050-plate-fracture-2024 |
| https://www.chinaqikan.com/thesis/view/9041071 | journal_article | 429  | case:teio-zdy-sichuan-zhongdian-fuxi-2025 |
| https://www.chinaqikan.com/thesis/view/9942472 | third_party_copy | 429  | case:tangshan-sanyou-lubricant-temp-2026 |
| https://www.controleng.com/facility-focuses-on-motors-to-prevent-energy-waste/ | industry_media | 403  | case:sheboygan-indiana-lift-station-check-valve-2009 |
| https://www.manuallib.com/download/2023-10-30/%E6%B0%94%E6%82%AC%E6%B5%AE%E7%A6%BB%E5%BF%83%E9%BC%93%E9%A3%8E%E6%9C%BA%E4%BD%BF%E7%94%A8%E6%89%8B%E5%86%8C.pdf | third_party_copy | 403  | manual:centrifugal-blower-zturbo-b |
| https://www.manuallib.com/download/manuals/CD311298625A281A8BB0887AB9BE2C73.pdf | third_party_copy | 403  | manual:baishide-bkw |
| https://www.manualslib.com/manual/1307031/Flygt-3202.html | third_party_copy | 403  | manual:flygt-3202 |
| https://www.manualslib.com/manual/2317796/Ksb-Amaprop-Gdstp-24130-Man-0004-P1.html | third_party_copy | 403  | manual:mixer-ksb-amaprop |
| https://www.nrc.gov/docs/ML1725/ML17252A195.pdf | official_public | 403  | case:dresden-nuclear-valve-motor-overvoltage-1976 |
| https://www.nrc.gov/docs/ML2014/ML20148R237.pdf | official_public | 403  | case:waterford3-dry-cooling-tower-fan-bolt-1988 |
| https://www.nrc.gov/docs/ML2021/ML20215C544.pdf | official_public | 403  | case:vogtle-containment-cooler-fan-grease-1986 |
| https://www.prosocius-assainissement.com/blog/realisations/courtry-depannage-reparation-pompe-relevage-reseau-eaux-pluviales-maison/ | manufacturer_article | 403  | case:courtry-float-jam-2026 |
| https://www.pumpsandsystems.com/peristaltic-pumps-solve-ferric-sulfate-clogging-problems | industry_media | 403  | case:maple-lodge-stp-ferric-dosing-clogging-2016 |
| https://www.pumpsandsystems.com/replacement-submersible-pumps-increase-lift-station-efficiency | industry_media | 403  | case:thief-river-falls-lift-station-bearing-2013 |
| https://www.waterworld.com/home/article/16189776/pumps-provide-lifecycle-energy-savings-for-resort-town | industry_media | 403  | case:lake-george-oversized-pump-vibration-2008 |
| https://www.waterworld.com/wastewater/article/16193033/pump-upgrade-resolves-shaking-leaking-seal-problems | industry_media | 403  | case:williams-monaco-wwtp-bearing-wear-2012 |
| https://www.watson-marlow.com/en-us/water-wastewater/case-studies/long-life-bredel-hose-pumps-thickened-sludge/ | manufacturer_article | 403  | case:terneuzen-wwtp-pcp-backpressure |
| https://www.wwdmag.com/collection-systems/article/10933384/flygt-a-xylem-brand-pumps-pumps-help-south-carolina-district-go-from-rags-to-riches | industry_media | 403  | case:wwdmag-flygt-james-island-2015 |
| https://www.wwdmag.com/collection-systems/article/10936549/wet-well-wonder | industry_media | 403  | case:xylem-columbus-oars-np3306-715-2017 |
| https://www.wwdmag.com/collection-systems/article/10994018/flygt-a-xylem-brand-no-compromise-on-reliability-a-wwtp-turns-on-a-dime | industry_media | 403  | case:wwdmag-flygt-ottawa-2020 |
| https://www.wwdmag.com/wastewater-treatment/article/10940325/solving-clogging-issues-in-wastewater-pumps | industry_media | 403  | case:wwdmag-grundfos-2015 |
| https://yalu-lib.ynu.edu.cn/article/detail.aspx?id=21278813 | journal_article | 403  | case:tongling-copper-sulfuric-cooling-tower-drift-2021 |
| https://yalu-lib.ynu.edu.cn/article/detail.aspx?id=40542071 | journal_article | 403  | case:rexa-s03-xiajiagang-thermal-relay-2011 |
| https://zh-cn.manuals.plus/teio/zdy-type-light-belt-filter-press-manual | third_party_copy | 403  | manual:belt-filter-teio-zdy |

## 服务端错误或网络异常（5xx / 超时 / DNS / TLS）

| URL | 层级 | HTTP / 说明 | 引用 |
|---|---|---|---|
| http://net.grundfos.com/qr/i/98142266 | official_pdf | — HEAD timeout | manual:grundfos-se-sl |
| http://www.fudizao.com | third_party_copy | — HEAD connection: [WinError 10054] 远程主机强迫关闭了一个现有的连接。 | manual:decanter-fudi |
| http://www.koovin.com/?a=downloadpdf&id=14283797&file_name=F65E28A880C8C575DCF90905E8473561&doaction=download | journal_article | — HEAD timeout | case:sinopec-shanghai-ethylene-sl98-reducer-gear-2012 |
| http://www.koovin.com/?a=downloadpdf&id=3043787&file_name=EE117D55E5DEE9276B207C06FF7C5A40&doaction=download | journal_article | — HEAD timeout | case:shaoxing-wwtp-imported-mixer-stator-overtemp-2012 |
| http://www.shturl.cc/168965ed5906df6f31f7b1b0512da704 | official_public | — HEAD dns: [Errno 11001] getaddrinfo failed | case:bluesprings-wwtp-3356-2024 |
| http://www.shturl.cc/2dbd3a0593502803cacc1c489900b5b10 | journal_article | — HEAD dns: [Errno 11001] getaddrinfo failed | case:zhongyuan-dahua-bird-sc4-01-faults-2004 |
| http://www.shturl.cc/300a5d3dc81fc883d995abb733b2809b0 | journal_article | — HEAD dns: [Errno 11001] getaddrinfo failed | case:liang-duo-lan-2009 |
| http://www.shturl.cc/356fa4e062a0069e9e685b134a38d77b | journal_article | — HEAD dns: [Errno 11001] getaddrinfo failed | case:jiaqing-feed-pump-motor-oil-leak-2022 |
| http://www.shturl.cc/359b20c2138d19fb74b5ec95519f43630 | journal_article | — HEAD dns: [Errno 11001] getaddrinfo failed | case:huang-jie-2001 |
| http://www.shturl.cc/55ab6dc6c1f2118ddda3e61b855fb4f73 | journal_article | — HEAD dns: [Errno 11001] getaddrinfo failed | case:nalinhe-2-coal-prep-filter-press-2020 |
| http://www.shturl.cc/5833bc861c4e85a8633d5b2e33771b170 | journal_article | — HEAD dns: [Errno 11001] getaddrinfo failed | case:wusong-wwtp-screw-pump-1998 |
| http://www.shturl.cc/68fb416def0a4887a5d5a2685b7e2c450 | journal_article | — HEAD dns: [Errno 11001] getaddrinfo failed | case:zhikai-zibo-wwtp-lw420-housing-buildup-2004 |
| http://www.shturl.cc/7d5084c79ee3e3a5242b7aa2346bfceb0 | journal_article | — HEAD dns: [Errno 11001] getaddrinfo failed | case:qiantang-wwtp-screw-pump-pressure-2011 |
| http://www.shturl.cc/93e34bf6d933fb8529917893e3581ca61 | journal_article | — HEAD dns: [Errno 11001] getaddrinfo failed | case:xu-jia-jian-2001 |
| http://www.shturl.cc/9df55445cd5f740a62b08bd668ccba5a0 | journal_article | — HEAD dns: [Errno 11001] getaddrinfo failed | case:zhongtai-coking-quick-open-filter-press-2018 |
| http://www.shturl.cc/da769a85d94f5da0cb2826b201dd7f3e1 | manufacturer_article | — HEAD dns: [Errno 11001] getaddrinfo failed | case:meishan-sc303-screw-press-2016 |
| http://www.shturl.cc/e1b88e6b69b0359f2a5f19539b4a255f0 | journal_article | — HEAD dns: [Errno 11001] getaddrinfo failed | case:anyang-steel-oxygen-cooling-tower-blade-shroud-2014 |
| http://www.shturl.cc/e57edeaee340ebd5274572d640685c6a | journal_article | — HEAD dns: [Errno 11001] getaddrinfo failed | case:fsr-daqing-jas145-cooling-2010 |
| http://www.shturl.cc/f02acb8f37ee3ec81a420ec108a51611 | journal_article | — HEAD dns: [Errno 11001] getaddrinfo failed | case:tongling-copper-sulfuric-cooling-tower-drift-2021 |
| http://www.shturl.cc/f7ae87c3cc02f4856bf98520190eccc80 | journal_article | — HEAD dns: [Errno 11001] getaddrinfo failed | case:tang-jian-2011 |
| http://www.sprintf.com/upload/file/20250912/202509121433522752.pdf | official_pdf | — HEAD timeout | manual:cooling-tower-sprintf-ct |
| http://zggsps.paperonce.org/Upload/PaperUpLoad/b168b9e0-ce17-483a-bd81-8e73e057cbac.pdf | journal_article | — HEAD timeout | case:carrousel-ditch-flowmaker-layout-2022 |
| https://cdn2.hubspot.net/hubfs/2515281/Resources/ALLIED~1.pdf | manufacturer_article | — HEAD timeout | case:allied-marley-27t-driveshaft-2018 |
| https://cms.media.wilo.com/cdndoc/wilo725822/11895213/wilo725822.pdf | manufacturer_article | — HEAD timeout | case:cayuga-heights-wwtp-pump-noise-2025 |
| https://cnww1985.com/news/show-3373.aspx | industry_media | — HEAD dns: [Errno 11001] getaddrinfo failed | case:urumqi-chengbei-wwtp-netzsch-screw-pump-blockage-2021 |
| https://dacemirror.sci-hub.st/journal-article/30b53a021ff439d634d2e5ef91eb9257/bullard2000.pdf | journal_article | 501  | case:eastman-belt-filter-2000 |
| https://discflo.com/resources/plug-free-sludge-pumping-how-village-creek-eliminated-clogs-and-cut-maintenance-with-discflo/ | manufacturer_article | — HEAD connection: Remote end closed connection without response | case:villagecreek-wwtp-cavitation-sludge-pumps |
| https://galvestonislandnews.com/public-works-week-in-review-for-april-24-2025-for-league-city/ | industry_media | — HEAD connection: Remote end closed connection without response | case:league-city-swrf-step-screen-gearbox-2025 |
| https://jsjs1982.com/upload/portal/20230213/f2e85f96ef432fda2ea0e1b4cae43459.pdf | journal_article | — HEAD tls: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: Hostname mismatch, certificate is not valid for 'jsjs1982.com'. (_ssl.c:1032) | case:shenzhen-guanlan-shaftless-screw-bend-2021 |
| https://jsjs1982.com/upload/portal/20260122/5c0e05dfebc439476d2127b9d58ac003.pdf | journal_article | — HEAD tls: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: Hostname mismatch, certificate is not valid for 'jsjs1982.com'. (_ssl.c:1032) | case:shanghai-waterworks-screw-wear-2025 |
| https://jurnal.umt.ac.id/index.php/mjtm/article/download/14794/pdf/43999 | journal_article | — HEAD timeout | case:seepex-bn10-6l-scum-suction-lift-2025 |
| https://jurnal.umt.ac.id/index.php/mjtm/article/view/14794 | journal_article | — HEAD timeout | case:seepex-bn10-6l-scum-suction-lift-2025 |
| https://keji.hebust.edu.cn/hbgykj/article/issue/2013_30_5 | journal_article | — HEAD tls: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: unable to get local issuer certificate (_ssl.c:1032) | case:puyang-wwtp-flygt-leakage-2013 |
| https://p.safehoo.com/Case/Case/Other/201806/1524962.shtml | industry_media | — HEAD tls: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: self-signed certificate (_ssl.c:1032) | case:xingye-hailuo-1004-belt-tear-2010 |
| https://servoeng.tistory.com/167 | industry_media | — HEAD connection: [WinError 10054] 远程主机强迫关闭了一个现有的连接。 | case:danfoss-vlt2822-apartment-booster-black-screen-2026 |
| https://sl.jiangsu.gov.cn/art/2025/9/22/art_85834_11647986.html | journal_article | — HEAD dns: [Errno 11001] getaddrinfo failed | case:jiangsu-water-screen-2025 |
| https://wilcoxon.com/wp-content/uploads/2022/08/Cooling-Tower-Vibration-Monitoring-case-study-Aux-Sable-v2.pdf | manufacturer_article | — HEAD timeout | case:aux-sable-cooling-tower-motor-reducer-bearing-2008 |
| https://www.dkitnews.com/529362 | industry_media | — HEAD timeout | case:gumi-dogae-drum-screen-gear-wear-2026 |
| https://www.docin.com/touch_new/preview_new.do?id=740249591 | journal_article | — HEAD timeout | case:shangjingtao-scraper-bolt-derail-2013 |
| https://www.durapump.co.uk/technical-support-resources/case-studies/tackling-costly-sewage-blockages-at-a-category-b-mens-prison/ | manufacturer_article | — HEAD timeout | case:flygt-3127-dura-prison-blockage |
| https://www.franklinmiller.com/latest-news/super-shredder-rescue | manufacturer_article | — HEAD connection: [WinError 10054] 远程主机强迫关闭了一个现有的连接。 | case:scotts-valley-wwtp-screw-pump-ragging-2025 |
| https://www.grundfos.com/au/about-us/cases/Open-S-tube-impeller-eliminates-clogging-at-wastewater-station | manufacturer_article | — HEAD timeout | case:grundfos-townsville-2024 |
| https://www.grundfos.com/ie/about-us/cases/one-small-box-saves-the-day-twice-in-pump-system-solution | manufacturer_article | — HEAD timeout | case:rose-creek-voltage-imbalance-2016 |
| https://www.grundfos.com/my/about-us/cases/mitigating-persistent-clogging-challenges-at-plant-kxg-034 | manufacturer_article | — HEAD timeout | case:grundfos-kxg034-2024 |
| https://www.grundfos.com/us/about-us/cases/solving-vapour-lock-issues-at-us-wastewater-treatment-plant | manufacturer_article | — HEAD timeout | case:bjwsa-point-south-dda-vapor-lock-2022 |
| https://www.h2o-china.com/paper/9184.html | industry_media | — HEAD timeout | case:fsr-tongxiang-guoyuanqiao-2007 |
| https://www.hnhu.cbpt.cnki.net/WKD/WebPublication/wkTextContent.aspx?colType=4&st=06&yt=2009 | journal_article | — HEAD tls: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: Hostname mismatch, certificate is not valid for 'www.hnhu.cbpt.cnki.net'. (_ssl.c:1032) | case:liang-duo-lan-2009 |
| https://www.hnstjt.com.cn/detail?id=6251 | official_public | — HEAD tls: [SSL: UNSAFE_LEGACY_RENEGOTIATION_DISABLED] unsafe legacy renegotiation disabled (_ssl.c:1032) | case:sanhe-waterworks-diaphragm-pump-vent-2023 |
| https://www.hnstjt.com.cn/detail?id=7665 | official_public | — HEAD tls: [SSL: UNSAFE_LEGACY_RENEGOTIATION_DISABLED] unsafe legacy renegotiation disabled (_ssl.c:1032) | case:weihui-tangzhuang-surface-aerator-motor-burn-2024 |
| https://www.jsme.or.jp/dmc/uploads/sites/40/2024/04/828_E_final_HP.pdf | official_public | — HEAD timeout | case:jingong-jsme-roots-base-vibration-2024 |
| https://www.jtekt-fluid.co.jp/blog/2026032411531816.html | industry_media | — HEAD tls: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: unable to get local issuer certificate (_ssl.c:1032) | case:jtekt-hydraulic-pump-reverse-rotation-2026 |
| https://www.jxyj1978.com/cn/article/pdf/preview/67cda4e9-474f-4f8c-a2e8-62e642474646.pdf | journal_article | — HEAD tls: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: Hostname mismatch, certificate is not valid for 'www.jxyj1978.com'. (_ssl.c:1032) | case:biogas-top-entry-mixer-overload-2025 |
| https://www.ksb.com/en-cl/lc/products/mixer/special/amamix/A09A | official_pdf | 503  | manual:mixer-ksb-amamix |
| https://www.ksb.com/en-us/know-how/magazine/news-on-applications/pukekohe | manufacturer_article | 503  | case:ksb-pukekohe-krt-2025 |
| https://www.ksb.com/fi-fi/magazine/news-on-applications/pumpingstation-altenstadt | manufacturer_article | 503  | case:ksb-altenstadt-wwtp-vibration-2025 |
| https://www.ksb.com/pt-pt/empresa/imprensa/arquivo/arquivo-2018/consultorio-bomba-submersivel-parte-o-veio | industry_media | 503  | case:ksb-amarex-krt-shaft-break-2018 |
| https://www.ksb.com/zh-cn/lc/%e4%ba%a7%e5%93%81/b%c3%a8ng/qi%c3%a1nshu%c7%90b%c3%a8ng/amarex-ns/A31A | official_pdf | 503  | manual:ksb-amarex-ns |
| https://www.ksb.com/zh-cn/lc/-/beng/qianshuibeng/amarex-ns/A31A | official_pdf | 503  | manual:ksb-amarex-n |
| https://www.mhgz.chinajournal.net.cn/WKB2/WebPublication/wkTextContent.aspx?colType=4&st=01&yt=2020 | journal_article | — HEAD tls: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: Hostname mismatch, certificate is not valid for 'www.mhgz.chinajournal.net.cn'. (_ssl.c:1032) | case:tongliao-jinmei-filter-cloth-2020 |
| https://www.oajrc.org/FileUpload/PdfFile/ff592bd1c9e0464da4184d31b72e23c7.pdf | journal_article | — HEAD timeout | case:miao-ping-2023 |
| https://www.sdblower.com/archives/25716.html | manufacturer_article | 502  | case:sdblower-safety-valve-2021 |
| https://www.xiaoxianmi.cn/4919.html | manufacturer_article | — HEAD timeout | case:magang-xmk560-filter-press-pressure-2022 |
| https://www.xiaoxianmi.cn/8968.html | journal_article | — HEAD timeout | case:baode-coal-prep-andritz-filter-press-2016 |
| https://www.xiaoxianmi.cn/en/3827.html | journal_article | — HEAD timeout | case:daqing-acrylic-filter-press-hydraulic-2006 |
| https://www.ybqysw.com/show-8-1527-1.html | official_public | — HEAD timeout | case:yibin-check-valve-2015 |
| https://www.ybqysw.com/show-8-2340-1.html | official_public | — HEAD timeout | case:yibin-4th-waterworks-scraper-motor-line-2017 |
| https://www.ybqysw.com/show-8-6512-1.html | official_public | — HEAD timeout | case:yibin-qingyuan-no5-waterworks-solenoid-valve-2023 |
| https://www.yeyaziyuan.com/public/uploads/journal/ercdoxgeyqq.pdf | journal_article | — HEAD tls: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: certificate has expired (_ssl.c:1032) | case:kelamayi-petrochemical-filter-press-2012 |
| https://zenodo.org/records/4294451/files/NUCET_article_60461.pdf?download=1 | journal_article | — HEAD dns: [Errno 11004] getaddrinfo failed | case:novovoronezh-npp-cooling-tower-deposits-2020 |
| https://zturbo.com/products/blower/ | third_party_copy | — HEAD tls: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: certificate has expired (_ssl.c:1032) | manual:centrifugal-blower-zturbo-b |

## 全部链接明细

| # | URL | 层级 | 结果 | HTTP / 说明 | 引用 |
|---:|---|---|---|---|---|
| 1 | http://chinaccm.cn/30/20200925/3005_6629610.shtml | official_public | 2xx | 200  | case:haohua-pvc-puller-proximity-2020 |
| 2 | http://cn21.com.cn/mag_24/hqyfz.html | journal_article | 2xx | 200  | case:sandashuitang-belt-filter-2013 |
| 3 | http://cs.zjol.com.cn/kzl/202610/t20261005_31949477.shtml | industry_media | 2xx | 200  | case:yuhuan-qianshui-typhoon-inlet-pump-2026 |
| 4 | http://dianda.cqvip.com/Qikan/Article/Detail?id=7107019490 | journal_article | 2xx | 200 redirect→http://dianda.cqvip.com/ | case:guo-lin-song-2022 |
| 5 | http://dianda.cqvip.com/Qikan/Article/Detail?id=7111546642 | journal_article | 2xx | 200 redirect→http://dianda.cqvip.com/ | case:shangjingtao-scraper-bolt-derail-2013<br>case:zhengzhou-xinqu-wwtp-tob52-commissioning-2024 |
| 6 | http://documentlibrary.xylemappliedwater.com/wp-content/blogs.dir/22/files/2012/11/flygt-3153-iom.pdf | official_pdf | 2xx | 200  | manual:flygt-3153 |
| 7 | http://gxqgps.com/html/qydj/ztlm/5099.html | official_public | 2xx | 200  | case:shijiazhuang-gxq-wwtp-pipe-leak |
| 8 | http://hebei.workercn.cn/c/2026-06-16/8826276.shtml | industry_media | 2xx | 200  | case:qinhuangdao-b2dq-bidirectional-runoff-2026 |
| 9 | http://jsj.lishui.gov.cn/art/2021/8/20/art_1229219406_58987080.html | official_public | 2xx | 200  | case:jinyun-shuangtan-waterworks-valve-body-rupture-2021 |
| 10 | http://jssl.paperopen.com/OA/pdfdow.aspx?Sid=202403012 | journal_article | 2xx | 200  | case:qi-jie-2024 |
| 11 | http://kananhui8.baijite.net/a/redianxinwen/20260908/57977.html | industry_media | 2xx | 200  | case:madiliang-5012-start-slip-2026 |
| 12 | http://lib.cqvip.com/Qikan/Article/Detail?id=1001066389 | journal_article | 受限 | 412  | case:jiangmen-wenchangsha-mixer-seal-bearing-2004 |
| 13 | http://lib.cqvip.com/Qikan/Article/Detail?id=21209512 | journal_article | 受限 | 412  | case:daqing-acrylic-filter-press-hydraulic-2006 |
| 14 | http://lib.cqvip.com/Qikan/Article/Detail?id=22823661 | journal_article | 受限 | 412  | case:sulzer-jiangxinzhou-rw6553-propeller-break-2006 |
| 15 | http://lib.cqvip.com/Qikan/Article/Detail?id=23994935 | journal_article | 受限 | 412  | case:lv-wei-shaftless-screw-idle-wear-2007 |
| 16 | http://lib.cqvip.com/Qikan/Article/Detail?id=30761320 | journal_article | 受限 | 412  | case:zhikai-chinalco-lw530-separation-2009 |
| 17 | http://lib.cqvip.com/Qikan/Article/Detail?id=3226339 | journal_article | 受限 | 412  | case:wusong-wwtp-screw-pump-1998 |
| 18 | http://lib.cqvip.com/Qikan/Article/Detail?id=35032524 | journal_article | 受限 | 412  | case:fsr-daqing-jas145-cooling-2010 |
| 19 | http://lib.cqvip.com/Qikan/Article/Detail?id=36358599 | journal_article | 受限 | 412  | case:qiantang-wwtp-screw-pump-pressure-2011 |
| 20 | http://lib.cqvip.com/Qikan/Article/Detail?id=36660124 | journal_article | 受限 | 412  | case:lanzhou-petrochemical-wwtp-centrifuge-instrument-faults-2010 |
| 21 | http://lib.cqvip.com/Qikan/Article/Detail?id=38573892 | journal_article | 受限 | 412  | case:zhikai-jinzhou-lw355-soft-joint-2011 |
| 22 | http://lib.cqvip.com/Qikan/Article/Detail?id=40720784 | journal_article | 受限 | 412  | case:shaoxing-wwtp-imported-mixer-stator-overtemp-2012 |
| 23 | http://lib.cqvip.com/Qikan/Article/Detail?id=46591778 | journal_article | 受限 | 412  | case:jiulishan-coal-prep-plate-break-2006<br>case:tianhong-coking-plate-leak-2008 |
| 24 | http://lib.cqvip.com/Qikan/Article/Detail?id=49273825 | journal_article | 受限 | 412  | case:shaoxing-centrifuge-retrofit-2014 |
| 25 | http://lib.cqvip.com/Qikan/Article/Detail?id=664966018 | manufacturer_article | 受限 | 412  | case:meishan-sc303-screw-press-2016 |
| 26 | http://lib.cqvip.com/Qikan/Article/Detail?id=665883230 | journal_article | 受限 | 412  | case:nanchang-metro-submersible-pump-faults-2015 |
| 27 | http://lib.cqvip.com/Qikan/Article/Detail?id=669051152 | journal_article | 受限 | 412  | case:shaoxing-wwtp-truss-suction-dredger-upgrade-2016 |
| 28 | http://lib.cqvip.com/Qikan/Article/Detail?id=669976386 | journal_article | 受限 | 412  | case:baode-coal-prep-andritz-filter-press-2016 |
| 29 | http://lib.cqvip.com/Qikan/Article/Detail?id=672399206 | journal_article | 受限 | 412  | case:zhikai-jianghan-lw450-clearance-vibration-2017 |
| 30 | http://lib.cqvip.com/Qikan/Article/Detail?id=675278276 | journal_article | 受限 | 412  | case:zhongtai-coking-quick-open-filter-press-2018 |
| 31 | http://lib.cqvip.com/Qikan/Article/Detail?id=7001860679 | journal_article | 受限 | 412  | case:ningbo-zhongjin-petrochemical-decanter-2019 |
| 32 | http://lib.cqvip.com/Qikan/Article/Detail?id=7104307028 | journal_article | 受限 | 412  | case:zhikai-lianyungang-lw760-bearing-noise-2021 |
| 33 | http://lib.cqvip.com/Qikan/Article/Detail?id=7388081 | journal_article | 受限 | 412  | case:chengzhuang-coal-prep-beam-bend-2003 |
| 34 | http://luzhou.scol.com.cn/m/sj/202410/82628564.html | industry_media | 2xx | 200 redirect→https://luzhou.scol.com.cn/m/sj/202410/82628564.html | case:luzhou-erdaoxi-pump-2024 |
| 35 | http://m.gongbaike.com/jixiexueshu/gongyi/510537.html | journal_article | 2xx | 200 redirect→http://www.gongbaike.com/jixiexueshu/gongyi/510537.html | case:benxi-cold-rolling-filter-press-2013 |
| 36 | http://m.gongbaike.com/jixiexueshu/sheji/519827.html | journal_article | 2xx | 200 redirect→http://www.gongbaike.com/jixiexueshu/sheji/519827.html | case:sandashuitang-belt-filter-2013 |
| 37 | http://m.qikan.cqvip.com/Article/ArticleDetail?id=7105820268 | journal_article | 受限 | 412  | case:tongling-copper-sulfuric-cooling-tower-drift-2021 |
| 38 | http://m.toutiao.com/group/7086402599867548168/ | industry_media | 2xx | 200 redirect→https://www.toutiao.com/article/7086402599867548168/?&source=m_redirect | case:jilin-petrochemical-cooling-tower-fan-bolt-2022 |
| 39 | http://m.toutiao.com/group/7537974905317458458/ | official_public | 2xx | 200 redirect→https://www.toutiao.com/article/7537974905317458458/?&source=m_redirect | case:taiyuan-longcheng-no1-pump-trip-2025 |
| 40 | http://m.toutiao.com/group/7559431200964739611/ | official_public | 2xx | 200 redirect→https://www.toutiao.com/article/7559431200964739611/?&source=m_redirect | case:taiyuan-fendong-check-valve-reverse-2025 |
| 41 | http://m.toutiao.com/group/7680406109126967854/ | industry_media | 2xx | 200 redirect→https://www.toutiao.com/article/7680406109126967854/?&source=m_redirect | case:taiyuan-fendong-impeller-2026 |
| 42 | http://m.toutiao.com/group/7701240416084525595/ | official_public | 2xx | 200 redirect→https://www.toutiao.com/article/7701240416084525595/?&source=m_redirect | case:taiyuan-jinyang-grit-pump-sand-2026 |
| 43 | http://m.toutiao.com/group/7720081660544401970/ | industry_media | 2xx | 200 redirect→https://www.toutiao.com/article/7720081660544401970/?&source=m_redirect | case:tai-yuan-wwtp-2026 |
| 44 | http://m.zk71.com/nw50131227/product/237809468.html | third_party_copy | 2xx | 200  | case:zhongtian-wwtp-2026 |
| 45 | http://net.grundfos.com/qr/i/98142266 | official_pdf | 网络异常 | — HEAD timeout | manual:grundfos-se-sl |
| 46 | http://new.isa-hsse.com/index.php?a=show&catid=210&id=22535 | third_party_copy | 2xx | 200  | case:ganhe-3-3-splice-vulcanization-2012 |
| 47 | http://news.cjn.cn/whpd/yw_19947/202601/t5256397.htm | industry_media | 2xx | 200  | case:wuhan-zoo-float-switch-failure-2026 |
| 48 | http://qikan.cqvip.com/Qikan/Article/Detail?id=10572937 | journal_article | 受限 | 412  | case:zhongyuan-dahua-bird-sc4-01-faults-2004 |
| 49 | http://sbglywx.juqk.net/sell/itemid-273830.shtml | journal_article | 2xx | 200  | case:chemical-plant-nm063by-mech-seal-2020 |
| 50 | http://sbglywx.juqk.net/sell/itemid-273832.shtml | journal_article | 2xx | 200  | case:jiuquhe-lift-pump-impeller-wear-2020 |
| 51 | http://sbglywx.juqk.net/sell/itemid-273879.shtml | journal_article | 2xx | 200  | case:zhuyingchun-andritz-d5lx-2022 |
| 52 | http://sh-bengzhan.com/M/html/1567392336.html | manufacturer_article | 2xx | 200  | case:flygt-3127-suzhou-bicester-thermal-relay-2026 |
| 53 | http://te2011.goootech.com/applications/detail/74005309.html | journal_article | 2xx | 200  | case:zhikai-chinalco-lw530-separation-2009 |
| 54 | http://wanfangdata.com.cn/details/detail.do?_type=perio&id=sbglywx201801033 | journal_article | 2xx | 200 redirect→https://d.wanfangdata.com.cn/periodical/sbglywx201801033 | case:changqing-drilling-lw600-centrifuge-faults-2018 |
| 55 | http://wap.app17.com/c156788/products/d11968355.html | manufacturer_article | 2xx | 200 redirect→https://www.app17.com/c156788/products/d11968355.html | case:huichuan-md300-vfd-panel-cable-loose-2026 |
| 56 | http://www.apcc2.ceec.net.cn/art/2025/4/30/art_8427_2521791.html | official_public | 2xx | 200  | case:suzhou-1-belt-tail-pulley-buildup-2025 |
| 57 | http://www.aqwater.com/web/?news_10/71054.html | official_public | 2xx | 200  | case:anqing-no2-waterworks-dosing-2022 |
| 58 | http://www.cciac.org.cn/m/html/article/2023-3/25025.html | official_public | 2xx | 200  | case:ningxia-sinopec-centrifuge-liner-2023 |
| 59 | http://www.chinacs.org.cn/about/a2894.html | journal_article | 2xx | 200  | case:xilinhaote-m102-frozen-coal-buildup-2012 |
| 60 | http://www.chinalanhua.cn/lhkjwz/%E6%B4%97%E7%85%A4%E5%8E%82%E8%BF%90%E8%BE%93%E8%AE%BE%E5%A4%87%E7%9A%84%E6%94%B9%E5%96%84.pdf | official_public | 2xx | 200 redirect→https://wanwang.aliyun.com/hosting/ipvisit_stop | case:lanhua-bofang-washer-slip-runoff |
| 61 | http://www.chinaqking.com/yc/2020/2639292.html | journal_article | 2xx | 200  | case:lanzhou-petrochemical-carbonate-pump-2020 |
| 62 | http://www.chinaqking.com/yc/2020/2708528.html | journal_article | 2xx | 200  | case:yanghui-plc-filter-press-proximity-2020 |
| 63 | http://www.chinaqking.com/yc/2021/2756131.html | third_party_copy | 2xx | 200  | case:jingdezhen-boom-conveyor-spillage-2021 |
| 64 | http://www.chinaqking.com/yc/2021/2856225.html | journal_article | 2xx | 200  | case:ksb-krt-yandong-wwtp-internal-wear-overcurrent-2021 |
| 65 | http://www.chinaqking.com/yc/2021/2870641.html | journal_article | 2xx | 200  | case:xian-jingfa-hypochlorite-gas-lock-2021 |
| 66 | http://www.chinaqking.com/yc/2021/2918108.html | third_party_copy | 2xx | 200  | case:guohua-ningdian-belt-slip-2021 |
| 67 | http://www.chinaqking.com/yc/2021/3203366.html | journal_article | 2xx | 200  | case:yulong-waterworks-filter-valve-leak-2021 |
| 68 | http://www.coale.com.cn/CN/10.11799/ce201801006 | journal_article | 2xx | 200  | case:lijialou-main-incline-start-slip-2018 |
| 69 | http://www.csteelnews.cn/xwzx/yhhy/202607/t20260722_111669.html | industry_media | 2xx | 200  | case:shougang-shuigang-s101-chute-plug-detector-2026 |
| 70 | http://www.csteelnews.com/qypd/scjy/202301/t20230120_70880.html | industry_media | 2xx | 200  | case:baowu-zhongnan-c201-level-sensor-fault-2023 |
| 71 | http://www.dewater123.com | third_party_copy | 2xx | 200  | manual:lifeng-mds410 |
| 72 | http://www.fudizao.com | third_party_copy | 网络异常 | — HEAD connection: [WinError 10054] 远程主机强迫关闭了一个现有的连接。 | manual:decanter-fudi |
| 73 | http://www.gkzdh.cn/cn/article/pdf/preview/50a72db8-f973-49f7-826c-081106375b3c.pdf | journal_article | 2xx | 200 redirect→http://www.gkzdh.cn/captcha/page?lang=cn | case:shicaocun-101-curved-chute-2023 |
| 74 | http://www.gzlydyj.com | third_party_copy | 2xx | 200  | manual:longyue-belt-filter |
| 75 | http://www.hbhgwater.com/news/gongshui/2025-03-05/1672.html | official_public | 2xx | 200  | case:huang-gang-2025 |
| 76 | http://www.hbhgwater.com/news/gongshui/3069.html | official_public | 2xx | 200  | case:huang-gang-xinqiaojie-2026 |
| 77 | http://www.hbhgwater.com/news/gongshui/74.html | official_public | 2xx | 200  | case:huanggang-no2-waterworks-butterfly-valve-gland-bolt-2024 |
| 78 | http://www.hebjxw.com/ShowInfo_xxyd.asp?id=1185 | industry_media | 2xx | 200  | case:hebei-flood-pump-voltage-drop-2017 |
| 79 | http://www.hgvalve.com/tech/df/1163.html | official_web | 2xx | 200  | manual:valve-hugong-hd741h |
| 80 | http://www.hnlhct.com/NewsView.Asp?ID=778401100 | official_public | 2xx | 200  | case:luohe-shanan-aeration-motor-overheat-2025 |
| 81 | http://www.isa-hsse.com/index.php?a=show&catid=210&id=23067 | official_public | 2xx | 200  | case:wanli-no1-mine-conveyor-belt-break-2011 |
| 82 | http://www.jiangsuwljx.com | third_party_copy | 受限 | 429  | manual:penstock-weilian-qld |
| 83 | http://www.jkd-hjgc.com/news/hyxw/752.html | journal_article | 2xx | 200  | case:zhongtai-coking-quick-open-filter-press-2018 |
| 84 | http://www.jkd-hjgc.com/uploads/soft/191020/Product%20instructions.pdf | official_pdf | 2xx | 200  | manual:plate-filter-jinkaidi |
| 85 | http://www.koovin.com/?a=downloadpdf&id=14283797&file_name=F65E28A880C8C575DCF90905E8473561&doaction=download | journal_article | 网络异常 | — HEAD timeout | case:sinopec-shanghai-ethylene-sl98-reducer-gear-2012 |
| 86 | http://www.koovin.com/?a=downloadpdf&id=3043787&file_name=EE117D55E5DEE9276B207C06FF7C5A40&doaction=download | journal_article | 网络异常 | — HEAD timeout | case:shaoxing-wwtp-imported-mixer-stator-overtemp-2012 |
| 87 | http://www.labbase.net/News/ShowNewsDetails-4-31-83C0BEC7130ADA90.html | journal_article | 2xx | 200  | case:zhikai-zibo-wwtp-lw420-housing-buildup-2004 |
| 88 | http://www.lyhb.cn/lyhbww/aqsc/202507/ff1bdfec942546f98fcc56a997e74946.shtml | official_public | 2xx | 200  | case:jiujiang-longyuan-shaftless-screw-jam-2025 |
| 89 | http://www.njlanjiang.com/lanjiang2013-Article-1619138/ | official_web | 2xx | 200 redirect→https://www.njlanjiang.com/lanjiang2013-Article-1619138/ | manual:lanjiang-rotary-screen |
| 90 | http://www.nybsweb.com/shny/20251118/html/content_20251118003006.htm | industry_media | 2xx | 206 redirect→https://www.nybsweb.com/shny/20251118/html/content_20251118003006.htm | case:xiannvhe-waterworks-inverter-parameter-2025 |
| 91 | http://www.othcn.com/technical/378.html | journal_article | 2xx | 200 redirect→https://www.othcn.com/technical/378.html | case:ca-carbonate-paper-machine-screw-pump-hardening-seal-2021 |
| 92 | http://www.rkqsjbj.com/Article-3436358.html | official_web | 2xx | 200  | manual:belt-conveyor-ruke |
| 93 | http://www.sanchang168.com/hangye/1492.html | journal_article | 2xx | 200  | case:fotang-wwtp-sludge-pump-dry-run-2020 |
| 94 | http://www.shbenke.com/UploadPict/xinwen/%E7%AB%A0%E4%B8%98%E4%B8%B0%E6%BA%90%E9%A3%8E%E6%9C%BA%E6%96%B0%E8%AF%B4%E6%98%8E%E4%B9%A6.pdf | third_party_copy | 2xx | 200  | manual:fengyuan-fsr |
| 95 | http://www.shsparkwater.com/newsitem/276808286 | official_public | 2xx | 200  | case:shanghai-xinghuo-sludge-valve |
| 96 | http://www.shsparkwater.com/newsitem/277982760 | official_public | 2xx | 200  | case:shanghai-xinghuo-centrifuge-solenoid-leak |
| 97 | http://www.shturl.cc/168965ed5906df6f31f7b1b0512da704 | official_public | 网络异常 | — HEAD dns: [Errno 11001] getaddrinfo failed | case:bluesprings-wwtp-3356-2024 |
| 98 | http://www.shturl.cc/2dbd3a0593502803cacc1c489900b5b10 | journal_article | 网络异常 | — HEAD dns: [Errno 11001] getaddrinfo failed | case:zhongyuan-dahua-bird-sc4-01-faults-2004 |
| 99 | http://www.shturl.cc/300a5d3dc81fc883d995abb733b2809b0 | journal_article | 网络异常 | — HEAD dns: [Errno 11001] getaddrinfo failed | case:liang-duo-lan-2009 |
| 100 | http://www.shturl.cc/356fa4e062a0069e9e685b134a38d77b | journal_article | 网络异常 | — HEAD dns: [Errno 11001] getaddrinfo failed | case:jiaqing-feed-pump-motor-oil-leak-2022 |
| 101 | http://www.shturl.cc/359b20c2138d19fb74b5ec95519f43630 | journal_article | 网络异常 | — HEAD dns: [Errno 11001] getaddrinfo failed | case:huang-jie-2001 |
| 102 | http://www.shturl.cc/55ab6dc6c1f2118ddda3e61b855fb4f73 | journal_article | 网络异常 | — HEAD dns: [Errno 11001] getaddrinfo failed | case:nalinhe-2-coal-prep-filter-press-2020 |
| 103 | http://www.shturl.cc/5833bc861c4e85a8633d5b2e33771b170 | journal_article | 网络异常 | — HEAD dns: [Errno 11001] getaddrinfo failed | case:wusong-wwtp-screw-pump-1998 |
| 104 | http://www.shturl.cc/68fb416def0a4887a5d5a2685b7e2c450 | journal_article | 网络异常 | — HEAD dns: [Errno 11001] getaddrinfo failed | case:zhikai-zibo-wwtp-lw420-housing-buildup-2004 |
| 105 | http://www.shturl.cc/7d5084c79ee3e3a5242b7aa2346bfceb0 | journal_article | 网络异常 | — HEAD dns: [Errno 11001] getaddrinfo failed | case:qiantang-wwtp-screw-pump-pressure-2011 |
| 106 | http://www.shturl.cc/93e34bf6d933fb8529917893e3581ca61 | journal_article | 网络异常 | — HEAD dns: [Errno 11001] getaddrinfo failed | case:xu-jia-jian-2001 |
| 107 | http://www.shturl.cc/9df55445cd5f740a62b08bd668ccba5a0 | journal_article | 网络异常 | — HEAD dns: [Errno 11001] getaddrinfo failed | case:zhongtai-coking-quick-open-filter-press-2018 |
| 108 | http://www.shturl.cc/da769a85d94f5da0cb2826b201dd7f3e1 | manufacturer_article | 网络异常 | — HEAD dns: [Errno 11001] getaddrinfo failed | case:meishan-sc303-screw-press-2016 |
| 109 | http://www.shturl.cc/e1b88e6b69b0359f2a5f19539b4a255f0 | journal_article | 网络异常 | — HEAD dns: [Errno 11001] getaddrinfo failed | case:anyang-steel-oxygen-cooling-tower-blade-shroud-2014 |
| 110 | http://www.shturl.cc/e57edeaee340ebd5274572d640685c6a | journal_article | 网络异常 | — HEAD dns: [Errno 11001] getaddrinfo failed | case:fsr-daqing-jas145-cooling-2010 |
| 111 | http://www.shturl.cc/f02acb8f37ee3ec81a420ec108a51611 | journal_article | 网络异常 | — HEAD dns: [Errno 11001] getaddrinfo failed | case:tongling-copper-sulfuric-cooling-tower-drift-2021 |
| 112 | http://www.shturl.cc/f7ae87c3cc02f4856bf98520190eccc80 | journal_article | 网络异常 | — HEAD dns: [Errno 11001] getaddrinfo failed | case:tang-jian-2011 |
| 113 | http://www.sprintf.com/upload/file/20250912/202509121433522752.pdf | official_pdf | 网络异常 | — HEAD timeout | manual:cooling-tower-sprintf-ct |
| 114 | http://www.sxkeda.com/?c_id=7&id=1413&lanmu=3&p=news_show | manufacturer_article | 2xx | 200 redirect→https://www.sxkeda.com/?c_id=7&id=1413&lanmu=3&p=news_show | case:daliuta-wwtp-lw350-centrifuge-debug-2022 |
| 115 | http://www.united-sqwater.com/Article.aspx?id=3396 | official_public | 2xx | 200  | case:suqian-2nd-waterworks-scraper-anchor-bolt-2014 |
| 116 | http://www.united-sqwater.com/Article.aspx?id=4135 | official_public | 2xx | 200  | case:suqian-2nd-waterworks-scraper-bolt-loose-2015 |
| 117 | http://www.united-sqwater.com/Article.aspx?id=5340 | official_public | 2xx | 200  | case:suqian-no1-waterworks-plate-filter-2016 |
| 118 | http://www.united-sqwater.com/Article.aspx?id=7832 | official_public | 2xx | 200  | case:gengche-wwtp-center-tube-suction-dredger-stop-2019 |
| 119 | http://www.united-sqwater.com/news_detail.aspx?id=4711&item=001003002 | official_public | 2xx | 200  | case:suqian-no2-waterworks-plate-filter-2015 |
| 120 | http://www.united-water.com/news_details/839.html | official_public | 2xx | 200 redirect→https://www.united-water.com/news_details/839.html | case:tongxiang-shenhe-screw-pump-wear-2021 |
| 121 | http://www.united-water.com/news_details/864.html | industry_media | 2xx | 200 redirect→https://www.united-water.com/news_details/864.html | case:tongxiang-lift-pump-impeller-2021 |
| 122 | http://www.united-xnwater.com/gsxw/2223.jhtml | official_public | 2xx | 200  | case:xian-ning-2020 |
| 123 | http://www.water8848.com/news/202012/04/125944.html | journal_article | 2xx | 200 redirect→https://www.water8848.com/news/202012/04/125944.html | case:shaoxing-phase2-centrifuge-2020 |
| 124 | http://www.waysources.com.cn/mobile/news/show.php?itemid=2551 | journal_article | 2xx | 200 redirect→http://www.waysources.com.cn/api/mobile.php?action=device&uri=http%3A%2F%2Fwww.waysources.com.cn%2Fnews%2Fshow.php%3Fitemid%3D2551 | case:xiaolan-waterworks-b353p-pac-2019 |
| 125 | http://www.whglhb.com/wap_news_detail/id/1467.html | manufacturer_article | 2xx | 200  | case:han-chuan-2025 |
| 126 | http://www.xiangyangwater.com/publish/cbnews/202406/26/cb4459_1.shtml | official_public | 2xx | 200  | case:xiangyang-mawangmiao-pump-screw-2024 |
| 127 | http://www.xzramsey.com/public/upload/temp/2026/10-09/49f613bd5d6777c73f4836565f52e7cc.PDF | official_pdf | 2xx | 200  | manual:screw-conveyor-ls-ramsey |
| 128 | http://www.yejinzb.com/gangchang/show-2847.html | industry_media | 2xx | 200  | case:hebei-chengde-filter-press-cloth-2025 |
| 129 | http://www.yejinzb.com/jishuwenxian/show-14127.html | journal_article | 2xx | 200  | case:shaoguan-3200-slag-pulley-lagging-2020 |
| 130 | http://www.yycljd.com/OASubCompany/informationdetails?id=4136 | manufacturer_article | 2xx | 200  | case:screw-conveyor-yyclj-j2616-fracture-2024 |
| 131 | http://www.yzjbf.cn/wap/contents.asp?tid=561 | manufacturer_article | 2xx | 200  | case:baijiacheng-basement-pump-noise-2012 |
| 132 | http://www.zhanerfengji.com/news/hangye/840.html | manufacturer_article | 2xx | 200  | case:zhaner-shenyang |
| 133 | http://xueshu.qikan.com.cn/preview/1/228/4589986 | third_party_copy | 2xx | 200  | case:liu-xiangbin-wwtp-grating |
| 134 | http://xuxingda.com/newsShow.asp?nID=6017 | manufacturer_article | 2xx | 200  | case:siemens-m430-pump-vfd-parameter-mismatch-2025 |
| 135 | http://xzramsey.com/articleList/14.html | official_pdf | 404/410 | 404  | manual:screw-conveyor-ls-ramsey |
| 136 | http://yc.sxrb.com/content/202607/27/c214752.html | industry_media | 2xx | 200 redirect→https://yc.sxrb.com/content/202607/27/c214752.html | case:shanxi-jianlong-cooling-tower-drift-retrofit-2026 |
| 137 | http://yjj.shenyang.gov.cn/html/YJGLJ/155304363988669/155304363988669/160931316803186/6398866919332271.html | official_public | 404/410 | 404 redirect→https://yjj.shenyang.gov.cn/html/YJGLJ/155304363988669/155304363988669/160931316803186/6398866919332271.html | case:shenyang-xinwuai-pump-station-closed-gate-2017 |
| 138 | http://yttv.yyth.com.cn/cnMb/yxkx/77463.html | official_public | 2xx | 200  | case:shuifu-yuntianhua-plate-filter-2025 |
| 139 | http://yzzjj.yangzhou.gov.cn/swyglzx/xwzx/qyxw/art/2026/art_504097d407c8423ca6024adee732d873.html | industry_media | 2xx | 200  | case:yangzhou-laiyinyuan-garage-pump-2026 |
| 140 | http://zggsps.paperonce.org/OA/pdfdow.aspx?Sid=201702017 | journal_article | 2xx | 200  | case:wenzhou-dongpian-sludge-screw-bending-2017<br>case:wenzhou-sludge-shaftless-screw-bend-2017 |
| 141 | http://zggsps.paperonce.org/OA/pdfdow.aspx?Sid=201814028 | journal_article | 2xx | 200  | case:netzsch-nemo-coating-wwtp-rotor-stator-wear-2018 |
| 142 | http://zggsps.paperonce.org/OA/pdfdow.aspx?Sid=202016025 | journal_article | 2xx | 200  | case:qige-3rd-drum-screen-ragging-2020 |
| 143 | http://zggsps.paperonce.org/Upload/PaperUpLoad/b168b9e0-ce17-483a-bd81-8e73e057cbac.pdf | journal_article | 网络异常 | — HEAD timeout | case:carrousel-ditch-flowmaker-layout-2022 |
| 144 | http://zhzy.juqk.net/sell/itemid-152660.shtml | journal_article | 2xx | 200  | case:ca-carbonate-paper-machine-screw-pump-hardening-seal-2021 |
| 145 | http://zyjyyhb.juqk.net/sell/itemid-161130.shtml | journal_article | 2xx | 200  | case:fotang-wwtp-sludge-pump-dry-run-2020 |
| 146 | https://amp.xylem.com/m/2c41c7e1419b771e/original/Bromstensstaden-Case-Study-EN.pdf | manufacturer_article | 2xx | 200  | case:xylem-bromstensstaden-3301 |
| 147 | https://api.grundfos.com/literature/Grundfosliterature-3379449.pdf | official_pdf | 2xx | 200  | manual:grundfos-sl1-slv |
| 148 | https://api.grundfos.com/literature/Grundfosliterature-4324852.pdf | official_pdf | 2xx | 200  | manual:grundfos-se-sl |
| 149 | https://api.grundfos.com/literature/Grundfosliterature-5616518.pdf | official_pdf | 404/410 | 404  | manual:dosing-pump-grundfos-dda |
| 150 | https://azure-na-assets.contentstack.com/v3/assets/bltea0920168e0f3423/blt439738853b80573a/68541e84c70c918878b91478/bn-2-12s-up-to-17-12s-en.pdf | official_pdf | 2xx | 200  | manual:screw-pump-seepex-bn |
| 151 | https://bbs.co188.com/thread-9143259-1-1.html | journal_article | 2xx | 200  | case:anyang-steel-oxygen-cooling-tower-blade-shroud-2014 |
| 152 | https://bbs.wtbworld.com/thread-1442-1-1.html | community_ugc | 2xx | 200  | case:bo-tuo-bang-bk5006-2020 |
| 153 | https://blog.sina.cn/dpool/blog/s/blog_13165eb7a0102zd4e.html | industry_media | 2xx | 200  | case:suolei-drum-screen-2025 |
| 154 | https://brownbros.com.au/files/Operating_Manuals/MANUAL_Flgyt_3102_Series_BBE.pdf | third_party_copy | 2xx | 200  | manual:flygt-3102 |
| 155 | https://brownbros.com.au/files/Operating_Manuals/MANUAL_Flgyt_3127_Series_BBE.pdf | third_party_copy | 2xx | 200  | manual:flygt-3127 |
| 156 | https://caledonia-environmental.co.uk/flygt-pump-repair-dundee/ | manufacturer_article | 2xx | 200  | case:caledonia-flygt-2026 |
| 157 | https://caledonia-environmental.co.uk/ksb-pump-station-repair-glasgow/ | manufacturer_article | 2xx | 200  | case:rutherglen-ksb-pump-station-contactor-2026 |
| 158 | https://cayugaheights.gov/the-wwtp-is-recognized-by-w2o/ | manufacturer_article | 2xx | 200  | case:cayuga-heights-wwtp-pump-noise-2025 |
| 159 | https://cdn2.hubspot.net/hubfs/2515281/Resources/ALLIED~1.pdf | manufacturer_article | 网络异常 | — HEAD timeout | case:allied-marley-27t-driveshaft-2018 |
| 160 | https://cgj.anqing.gov.cn/xxfb/gzdt/cgyw/2002235951.html | official_public | 2xx | 200  | case:anqing-sludge-pump-2022 |
| 161 | https://chem.jgvogel.cn/c1384221.shtml | journal_article | 2xx | 200  | case:process-paifang-pump-overheat-2024 |
| 162 | https://cms.media.wilo.com/cdndoc/wilo725822/11895213/wilo725822.pdf | manufacturer_article | 网络异常 | — HEAD timeout | case:cayuga-heights-wwtp-pump-noise-2025 |
| 163 | https://cms.media.wilo.com/dcidocpfinder/wilo680011/9050867/wilo680011.pdf | official_pdf | 2xx | 200  | manual:wilo-rexa-mini3-s |
| 164 | https://cms.media.wilo.com/dcidocpfinder/wilo791325/11861277/wilo791325.pdf | official_pdf | 2xx | 200  | manual:wilo-rexa-pro-s03 |
| 165 | https://cms.media.wilo.com/dcidocpfinder/wilo791393/11798381/wilo791393.pdf | official_pdf | 2xx | 200  | manual:wilo-rexa-pro-s04 |
| 166 | https://cnww1985.com/news/show-3373.aspx | industry_media | 网络异常 | — HEAD dns: [Errno 11001] getaddrinfo failed | case:urumqi-chengbei-wwtp-netzsch-screw-pump-blockage-2021 |
| 167 | https://csglj.np.gov.cn/cms/html/npscsglxzzfj/2023-12-15/2076331133.html | official_public | 2xx | 200  | case:flygt-3127-guangze-wenchang-blockage-2023 |
| 168 | https://cuwa.org.cn/category/zonghexinwen/48016.html | official_public | 2xx | 200  | case:jinyang-wwtp-diaphragm-2026 |
| 169 | https://cuwa.org.cn/category/zonghexinwen/51151.html | official_public | 2xx | 200  | case:baimiao-waterworks-2026 |
| 170 | https://d.wanfangdata.com.cn/periodical/yjsbglywx202505009 | journal_article | 2xx | 200  | case:centrifugal-blower-angang-air-suspension-surge-2025 |
| 171 | https://d3pcsg2wjq9izr.cloudfront.net/files/5306/articles/8987/171.pdf | journal_article | 2xx | 200  | case:cross-irondequoit-wwtp-vibration-2006 |
| 172 | https://dacemirror.sci-hub.st/journal-article/30b53a021ff439d634d2e5ef91eb9257/bullard2000.pdf | journal_article | 5xx | 501  | case:eastman-belt-filter-2000 |
| 173 | https://discflo.com/resources/plug-free-sludge-pumping-how-village-creek-eliminated-clogs-and-cut-maintenance-with-discflo/ | manufacturer_article | 网络异常 | — HEAD connection: Remote end closed connection without response | case:villagecreek-wwtp-cavitation-sludge-pumps |
| 174 | https://documents.dnrec.delaware.gov/Admin/Documents/dnrec-hearings/2019-P-W-0016/2019%2007%2018%2020190717%20ANSRWRF%20OM%20Plan%20Section%201.pdf | official_pdf | 2xx | 200  | manual:surface-aerator-aqua-jet |
| 175 | https://documents.dnrec.delaware.gov/Admin/Documents/dnrec-hearings/2019-P-W-0016/2019%2007%2018%2020190717%20ANSRWRF%20OM%20Plan%20Section%202.pdf | official_pdf | 2xx | 200  | manual:surface-aerator-aqua-jet |
| 176 | https://documents.dnrec.delaware.gov/Admin/Documents/dnrec-hearings/2019-P-W-0016/2019%2007%2018%2020190717%20ANSRWRF%20OM%20Plan%20Section%203.pdf | official_pdf | 2xx | 200  | manual:surface-aerator-aqua-jet |
| 177 | https://documents.dnrec.delaware.gov/Admin/Documents/dnrec-hearings/2019-P-W-0016/2019%2007%2018%2020190717%20ANSRWRF%20OM%20Plan%20Section%204.pdf | official_pdf | 2xx | 200  | manual:surface-aerator-aqua-jet |
| 178 | https://duwauthority.org/2023/09/aug2023/ | official_public | 2xx | 200  | case:duwa-biosolids-dryer-stator-swelling-2025 |
| 179 | https://duwauthority.org/2024/07/may2024/ | official_public | 2xx | 200  | case:duwa-biosolids-dryer-stator-swelling-2025 |
| 180 | https://duwauthority.org/wp-content/uploads/2025/02/DUWA-Meeting-Minutes-20250109_Final.pdf | official_public | 2xx | 200  | case:duwa-biosolids-dryer-stator-swelling-2025 |
| 181 | https://dwqr.scot/media/gkxhdhfn/dwqr-incident-assessment-for-incident-number-13368-at-tomich-wtw-in-april-2023.pdf | official_public | 2xx | 200  | case:tomich-wtw-hypochlorite-siphon-overdose-2023 |
| 182 | https://dwqr.scot/media/mwpfbhi3/dwqr-incident-assesment-south-uist-wtw-11456-january-2021.pdf | official_public | 2xx | 200  | case:south-uist-wtw-hypochlorite-airlock-2021 |
| 183 | https://edge.sitecorecloud.io/nationaloilc616-novinc-qa-27ab/media/-/media/nov/files/products/caps/fluid-motion-solutions/fluid-motion-solutions-service-and-aftermarket-offerings/certified-vibration-analysis-case-study.pdf | manufacturer_article | 404/410 | 404  | case:nov-blue-plains-chemineer-23gtp15-structure-vibration-2022 |
| 184 | https://empoweringpumps.com/mixing-wastewater-into-cash-mixer-replacement-project/ | industry_media | 2xx | 200  | case:henderson-segler-wrf-mixer-moisture-2012 |
| 185 | https://en.hcbyjx.com/jishuzhici/1163.html | journal_article | 2xx | 200  | case:shaoxing-phase2-centrifuge-2020 |
| 186 | https://en.hcbyjx.com/jishuzhici/1223.html | journal_article | 2xx | 200  | case:zhuyingchun-andritz-d5lx-2022 |
| 187 | https://en.hcbyjx.com/jishuzhici/1243.html | manufacturer_article | 2xx | 200  | case:wenjiang-tech-park-wwtp-feed-optimization-2024 |
| 188 | https://en.hcbyjx.com/jishuzhici/1348.html | journal_article | 2xx | 200  | case:zhongyuan-dahua-bird-sc4-01-faults-2004 |
| 189 | https://en.hcbyjx.com/jishuzhici/180.html | journal_article | 2xx | 200  | case:changqing-drilling-lw600-centrifuge-faults-2018 |
| 190 | https://epaper.ceic.com/pad/content/202603/04/content_20541.html | industry_media | 2xx | 200  | case:wulanmulun-702-cleaner-2026 |
| 191 | https://files.avkvalves.com/updated-ftp/downloads/avk%20gate%20valves%20s36_s570_iom%20manual_448445.pdf | official_pdf | 2xx | 200  | manual:valve-avk-s36-s570 |
| 192 | https://files.h2o-china.com/paper/200801/232191201101560.pdf | journal_article | 2xx | 200  | case:daqing-dongcheng-belt-thickener-2005 |
| 193 | https://flyjk.ghs.cn/c/2020-10-16/491099.shtml | journal_article | 2xx | 200  | case:ningbo-zhongjin-petrochemical-decanter-2019 |
| 194 | https://galvestonislandnews.com/public-works-week-in-review-for-april-24-2025-for-league-city/ | industry_media | 网络异常 | — HEAD connection: Remote end closed connection without response | case:league-city-swrf-step-screen-gearbox-2025 |
| 195 | https://gs.chinamine-safety.gov.cn/web/searchInfo.shtml?infoid=1365558023540060&channelid=1242016602317333 | official_public | 2xx | 200  | case:daliu-1403-conveyor-edge-wear-2015 |
| 196 | https://gygongshui.com/content/?1795.html | official_public | 2xx | 200  | case:wuyang-surface-waterworks-centrifuge-blockage-2025 |
| 197 | https://gzw.yangzhou.gov.cn/ywzx/qydt/art/2026/art_d997cf003ea04ea7a3258ce3b9bddccd.html | official_public | 2xx | 200  | case:yangzhou-no1-waterworks-solenoid-microswitch-2026 |
| 198 | https://hcbyjx.com/hangyexinwen/860.html | manufacturer_article | 2xx | 200  | case:kunming-main-city-sludge-centrate-2024 |
| 199 | https://hcbyjx.com/jishuzhici/1253.html | manufacturer_article | 2xx | 200  | case:hulunbuir-jinxin-diff-bearing-2024 |
| 200 | https://hgzb.cbpt.cnki.net/WKB/WebPublication/wkTextContent.aspx?colType=4&st=02&yt=2008 | journal_article | 2xx | 200 redirect→https://hgzb.cbpt.cnki.net/WKB/showValidateCode.aspx | case:shida-shenghe-hwd100-40-bearing-gear-noise-2008 |
| 201 | https://hidrasrl.com.ar/fichas/(M10)%203315.180.pdf | third_party_copy | 2xx | 200  | manual:flygt-3315 |
| 202 | https://hidrasrl.com.ar/fichas/(M7)%20NP%203171.pdf | third_party_copy | 2xx | 200  | manual:flygt-3171 |
| 203 | https://hidrasrl.com.ar/fichas/(M9)%203301.180.pdf | third_party_copy | 2xx | 200  | manual:flygt-3301 |
| 204 | https://hj.chncgri.cn/cn/article/pdf/preview/0cc2c95f-0869-4b0b-bd0d-772059f49911.pdf | journal_article | 2xx | 200 redirect→https://hj.chncgri.cn/captcha/page?lang=cn | case:taiping-splice-vulcanization-2020 |
| 205 | https://hnhu.cbpt.cnki.net/WKD/WebPublication/wkTextContent.aspx?colType=4&st=05&yt=2022 | journal_article | 2xx | 200 redirect→https://hnhu.cbpt.cnki.net/WKD/showValidateCode.aspx | case:jiaqing-feed-pump-motor-oil-leak-2022 |
| 206 | https://huanbao.bjx.com.cn/news/20191015/1013160.shtml | journal_article | 2xx | 200  | case:beijing-no9-waterworks-weir-2019 |
| 207 | https://huangbeng.com/xinwenzhongxin/331.html | manufacturer_article | 2xx | 200  | case:huangbeng-shanxi-wwtp-pressure-joint-2020 |
| 208 | https://hydrounit.ru/produkty/flygt-n-3356/ | third_party_copy | 2xx | 200  | manual:flygt-3356 |
| 209 | https://hydrounit.ru/produkty/flygt-n-3400/ | third_party_copy | 2xx | 200  | manual:flygt-3400 |
| 210 | https://hydrounit.ru/wp-content/uploads/IOM.N3001-2.pdf | third_party_copy | 2xx | 200  | manual:flygt-3231<br>manual:flygt-3306<br>manual:flygt-3312<br>… 等 5 项 |
| 211 | https://hydrounit.ru/wp-content/uploads/TS.N3001-2.pdf | third_party_copy | 2xx | 200  | manual:flygt-3231<br>manual:flygt-3306<br>manual:flygt-3356<br>… 等 4 项 |
| 212 | https://hysy.shopc.com.cn/cn/article/doi/10.3969/j.issn.1008-2336.2025.01.098 | journal_article | 2xx | 200  | case:shengli-offshore-sand-pump-50hz-on-60hz-2025 |
| 213 | https://ilpa.com.tr/admin/PICS/webfiles/885842_250_en_US_2024_08_IOM3069.pdf | third_party_copy | 2xx | 200  | manual:flygt-3069 |
| 214 | https://image.bearing.cn/cnbearing/zylw_pic/lw-1062.pdf | journal_article | 2xx | 200  | case:chen-lin-qiong-2018 |
| 215 | https://img.jdzj.com/UserDocument/2015b/huadong0001/Document/20150919152839.pdf | third_party_copy | 2xx | 206  | manual:huadong-hdsr |
| 216 | https://img.jdzj.com/UserDocument/2015c/8longyue8/Document/20160721100058.pdf | third_party_copy | 2xx | 206  | manual:longyue-belt-filter |
| 217 | https://img2.goepe.com/2016111/2_1478229288_7939.pdf | third_party_copy | 2xx | 200  | manual:lifeng-mds410 |
| 218 | https://img51.a-bm.cn/5/20130828/635133059857763321579.pdf | third_party_copy | 受限 | 403  | manual:decanter-fudi |
| 219 | https://img64.bf35.com/5/20140305/635296266294198421508.pdf | third_party_copy | 受限 | 403  | case:wang-youjun |
| 220 | https://indtechcase.jgcm.ac.cn/article/pdf/first/e4fd175d-a4cf-4889-a535-4c1ad27f7dda.pdf | official_public | 受限 | 403  | case:hu-kai-2025 |
| 221 | https://industrial-motor-maintenance.com/case/317/ | manufacturer_article | 2xx | 200  | case:kasukabe-water-pump-bearing-noise-2020 |
| 222 | https://inter-pumps.ru/files/ksb/amarex-krt/amarex-krt-dn-40-300-rukovodstvo.pdf | third_party_copy | 2xx | 200  | manual:ksb-amarex-krt |
| 223 | https://iopscience.iop.org/article/10.1088/1742-6596/2174/1/012084 | journal_article | 2xx | 200  | case:guo-liyu-2022-water-source-heat-pump-seal-binding |
| 224 | https://jjc.cq.gov.cn/web/aritcle/web/content_1455445909111635968.html | official_public | 2xx | 200  | case:songzao-9-27-conveyor-fire-2021 |
| 225 | https://jsjs1982.com/upload/portal/20230213/f2e85f96ef432fda2ea0e1b4cae43459.pdf | journal_article | 网络异常 | — HEAD tls: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: Hostname mismatch, certificate is not valid for 'jsjs1982.com'. (_ssl.c:1032) | case:shenzhen-guanlan-shaftless-screw-bend-2021 |
| 226 | https://jsjs1982.com/upload/portal/20260122/5c0e05dfebc439476d2127b9d58ac003.pdf | journal_article | 网络异常 | — HEAD tls: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: Hostname mismatch, certificate is not valid for 'jsjs1982.com'. (_ssl.c:1032) | case:shanghai-waterworks-screw-wear-2025 |
| 227 | https://jurnal.umt.ac.id/index.php/mjtm/article/download/14794/pdf/43999 | journal_article | 网络异常 | — HEAD timeout | case:seepex-bn10-6l-scum-suction-lift-2025 |
| 228 | https://jurnal.umt.ac.id/index.php/mjtm/article/view/14794 | journal_article | 网络异常 | — HEAD timeout | case:seepex-bn10-6l-scum-suction-lift-2025 |
| 229 | https://kaopu369.com/news/24 | manufacturer_article | 2xx | 200  | case:kaopu-wwtp-2026 |
| 230 | https://keji.hebust.edu.cn/hbgykj/article/issue/2013_30_5 | journal_article | 网络异常 | — HEAD tls: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: unable to get local issuer certificate (_ssl.c:1032) | case:puyang-wwtp-flygt-leakage-2013 |
| 231 | https://kennedyind.com/projects/pumps/Project_June2019_MtClemens_WWTP.pdf | manufacturer_article | 2xx | 200  | case:mount-clemens-wwtp-pump-wear-2019 |
| 232 | https://ksjx.cbpt.cnki.net/WKD/WebPublication/wkTextContent.aspx?colType=4&st=01&yt=2003 | journal_article | 2xx | 200 redirect→https://ksjx.cbpt.cnki.net/WKD/showValidateCode.aspx | case:chengzhuang-coal-prep-beam-bend-2003 |
| 233 | https://live-commerce-proxy-e2e-sales.ksb.com/rest/v2/ksb/users/anonymous/odata/disfile?application=PDF&documentType=YTO&documentNumber=2563.81&documentPart=ZH&documentVersion=18&checksum=aad76574888418a2030c302395503e687499240d167516d896bc36425577ee1f&extension=PDF&mimetype=application/pdf&obsolete=true | official_pdf | 404/410 | 404  | manual:ksb-amarex-n |
| 234 | https://live-commerce-proxy-e2e-sales.ksb.com/rest/v2/ksb/users/anonymous/odata/disfile?application=PDF&documentType=YTO&documentNumber=2563.86&documentPart=ZH&documentVersion=06&checksum=95bd3a455a453b519c37378cf3a73e124b220067abb8adf02baf894475557c69&extension=PDF&mimetype=application/pdf&obsolete=true | official_pdf | 404/410 | 404  | manual:ksb-amarex-ns |
| 235 | https://live-commerce-proxy-e2e-sales.ksb.com/rest/v2/ksb/users/anonymous/odata/disfile?documentNumber=1592.82&documentPart=EN&documentVersion=17&checksum=21cc7a744a11ccd6fcc7e6648034fea1db8712f2b0a1c8c42c5c241fd6056e4e&salesOrg=5099&documentType=YTO&extension=PDF | official_pdf | 404/410 | 404  | manual:mixer-ksb-amamix |
| 236 | https://m.book118.com/html/2015/0817/23576505.shtm | journal_article | 2xx | 200 redirect→https://max.book118.com/html/2015/0817/23576505.shtm | case:sinopec-shanghai-ethylene-sl98-reducer-gear-2012 |
| 237 | https://m.book118.com/html/2016/1017/59674378.shtm | third_party_copy | 2xx | 200 redirect→https://max.book118.com/html/2016/1017/59674378.shtm | manual:baishide-bk |
| 238 | https://m.book118.com/html/2016/1206/68785325.shtm | third_party_copy | 2xx | 200 redirect→https://max.book118.com/html/2016/1206/68785325.shtm | manual:screw-press-techase-tech |
| 239 | https://m.book118.com/html/2019/1127/8115002075002065.shtm | third_party_copy | 2xx | 200 redirect→https://max.book118.com/html/2019/1127/8115002075002065.shtm | case:xingtai-coal-prep-kx200-proximity |
| 240 | https://m.book118.com/html/2021/1005/7060121053004015.shtm | third_party_copy | 2xx | 200 redirect→https://max.book118.com/html/2021/1005/7060121053004015.shtm | manual:screw-press-techase-tech |
| 241 | https://m.book118.com/html/2024/1218/7000121032010011.shtm | third_party_copy | 2xx | 200 redirect→https://max.book118.com/html/2024/1218/7000121032010011.shtm | manual:suction-dredger-zcx |
| 242 | https://m.chem17.com/product/detail/40192107.html | third_party_copy | 2xx | 200  | manual:screw-conveyor-duan-wls |
| 243 | https://m.chem17.com/tech_news/detail/3530580.html | journal_article | 2xx | 200  | case:lanzhou-petrochemical-wwtp-centrifuge-instrument-faults-2010 |
| 244 | https://m.chem17.com/tech_news/detail/4237885.html | third_party_copy | 2xx | 200  | manual:screw-conveyor-duan-wls |
| 245 | https://m.doc88.com/p-3045973979109.html | journal_article | 2xx | 200  | case:fsr-chifeng-wl32-gear-2004 |
| 246 | https://m.doc88.com/p-3982166818414.html | journal_article | 2xx | 200  | case:xinjiang-huatai-filter-press-fault-analysis |
| 247 | https://m.doc88.com/p-7058078239069.html | journal_article | 2xx | 200  | case:xinjiang-huatai-filter-press-2012 |
| 248 | https://m.doc88.com/p-7708313698423.html | third_party_copy | 2xx | 200  | case:luoyang-drainage-qw-pump-faults |
| 249 | https://m.hbzhan.com/st660722/article_1610082.html | third_party_copy | 2xx | 200  | manual:screw-conveyor-duan-wls |
| 250 | https://m.hnmsw.com/show_articlemobile.php?articleID=299421 | industry_media | 2xx | 200  | case:xinshao-chenzhou-1a-filter-press-pressure-2026 |
| 251 | https://m.renrendoc.com/free-down/7154063141000054.pdf | journal_article | 2xx | 200  | case:lugouqiao-decanter-operation-2006 |
| 252 | https://m.renrendoc.com/paper/104863829.html | third_party_copy | 2xx | 200 redirect→https://www.renrendoc.com/paper/104863829.html | manual:tianxing-cg7d |
| 253 | https://m.renrendoc.com/paper/182655449.html | third_party_copy | 2xx | 200 redirect→https://www.renrendoc.com/paper/182655449.html | manual:plate-filter-jingjin-kzg |
| 254 | https://m.renrendoc.com/paper/184711763.html | third_party_copy | 2xx | 200 redirect→https://www.renrendoc.com/paper/184711763.html | manual:baishide-bk |
| 255 | https://m.renrendoc.com/paper/196318385.html | third_party_copy | 2xx | 200 redirect→https://www.renrendoc.com/paper/196318385.html | manual:suction-dredger-zcx |
| 256 | https://m.renrendoc.com/paper/200364503.html | journal_article | 2xx | 200 redirect→https://www.renrendoc.com/paper/200364503.html | case:anyang-steel-oxygen-cooling-tower-blade-shroud-2014 |
| 257 | https://m.renrendoc.com/paper/239003226.html | third_party_copy | 2xx | 200 redirect→https://www.renrendoc.com/paper/239003226.html | case:jinbang-chemical-fbxy-filter-press-2023 |
| 258 | https://m.renrendoc.com/paper/343872680.html | third_party_copy | 2xx | 200 redirect→https://www.renrendoc.com/paper/343872680.html | case:ganquanpu-industrial-park-sludge-pump-head-2016 |
| 259 | https://m.sohu.com/a/349524920_100076188/ | industry_media | 2xx | 200  | case:huadong-motor-burn-2019 |
| 260 | https://m.sohu.com/a/356884136_120007688/ | industry_media | 2xx | 200  | case:sohu-blower-reverse-2019 |
| 261 | https://m.sohu.com/a/444179878_120896732 | industry_media | 2xx | 200  | case:bkw-changyuanxing-belt-slip-2021 |
| 262 | https://m.sohu.com/a/573343612_554575/ | industry_media | 2xx | 200  | case:fushilan-gearbox-joint-2022 |
| 263 | https://m.weibo.cn/detail/5379318973992276 | industry_media | 404/410 | 404  | case:keqiao-zhanglou-pump-station-power-outage-2026 |
| 264 | https://manuals.plus/m/024c41851dcd1b610b9ee54dff8a4dfc01bb89228c1e7d4beab96704013491ca_optim.pdf | third_party_copy | 受限 | 403 redirect→https://manuals.plus/m/024c41851dcd1b610b9ee54dff8a4dfc01bb89228c1e7d4beab96704013491ca | manual:belt-filter-teio-zdy |
| 265 | https://manuals.plus/teio/zdy-type-light-belt-filter-press-manual | third_party_copy | 受限 | 403  | manual:belt-filter-teio-zdy |
| 266 | https://manualzz.com/doc/10412956/marley-nc-%E9%92%A2%E7%BB%93%E6%9E%84%E5%86%B7%E5%8D%B4%E5%A1%94-%E5%86%B7%E5%8D%B4%E5%A1%94-%E7%94%A8%E6%88%B7%E6%89%8B%E5%86%8C | third_party_copy | 受限 | 403  | manual:cooling-tower-marley-nc |
| 267 | https://max.book118.com/html/2017/0624/117647171.shtm | third_party_copy | 2xx | 200  | case:xingtai-coal-prep-kx200-proximity |
| 268 | https://max.book118.com/html/2021/1005/7060121053004015.shtm | third_party_copy | 2xx | 200  | manual:screw-press-techase-tech |
| 269 | https://max.book118.com/html/2025/1127/6204053041012020.shtm | journal_article | 2xx | 200  | case:zhengzhou-xinqu-wwtp-tob52-commissioning-2024 |
| 270 | https://mccmeetingspublic.blob.core.usgovcloudapi.net/mswdca-meet-281bd0c2509a4956a40997adfaf9d558/ITEM-Attachment-001-e567ce6327a54c18af75634ba91b4dd6.pdf | official_public | 2xx | 200  | case:mswd-vista-booster-airlock-2024 |
| 271 | https://mollmotor.at/klaeranlage-tulln-37-kw-hochwasserpumpe-erfolgreich-instandgesetzt/ | manufacturer_article | 受限 | 403  | case:tulln-wwtp-highwater-pump-2026 |
| 272 | https://mtjg.cbpt.cnki.net/WKB2/WebPublication/wkTextContent.aspx?colType=4&yt=2020&st=07 | journal_article | 2xx | 200 redirect→https://mtjg.cbpt.cnki.net/WKB2/showValidateCode.aspx | case:nalinhe-2-coal-prep-filter-press-2020 |
| 273 | https://mtkxjs.com.cn/cn/article/pdf/preview/35d43b83-7bcd-4ee9-97ac-c6251925d36f.pdf | journal_article | 2xx | 200 redirect→https://www.mtkxjs.com.cn//captcha/page?lang=cn | case:xilinhaote-m102-frozen-coal-buildup-2012 |
| 274 | https://news.eggerpumps.com/increasing-the-availability-of-intake-pump-stations-case-study/ | manufacturer_article | 2xx | 200  | case:saarland-intake-pumps-wear-2016 |
| 275 | https://noticias.santacruz.gob.ar/organismos/entes-publicos/servicios-publicos/cortes-de-energia-y-trabajos-de-reparacion-en-santa-cruz-debido-al-temporal-de-viento | official_public | 2xx | 200  | case:santacruz-caleta-olivia-3315-2025 |
| 276 | https://noticias.santacruz.gob.ar/organismos/entes-publicos/servicios-publicos/la-planta-de-osmosis-de-caleta-olivia-se-encuentra-en-funcionamiento-tras-tareas-de-mantenimiento | official_public | 2xx | 200  | case:santacruz-caleta-olivia-3315-2025 |
| 277 | https://noticias.santacruz.gob.ar/organismos/entes-publicos/servicios-publicos/servicios-publicos-realizo-trabajos-de-mantenimiento-en-la-planta-impulsora-y-del-suministro-electrico-en-zona-norte | official_public | 2xx | 200  | case:santacruz-puerto-deseado-3301-2025 |
| 278 | https://p.safehoo.com/Case/Case/Other/201806/1524962.shtml | industry_media | 网络异常 | — HEAD tls: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: self-signed certificate (_ssl.c:1032) | case:xingye-hailuo-1004-belt-tear-2010 |
| 279 | https://pdfcoffee.com/failure-analisys-pdf-free.html | third_party_copy | 受限 | 403  | case:petrorabigh-cooling-tower-gearbox-2010 |
| 280 | https://pdfs.semanticscholar.org/25da/ce77eb47fad9389ce31aec9fdda05b9acce4.pdf | journal_article | 2xx | 200  | case:bahar-gaza-3312-775-2024 |
| 281 | https://processengineering.co.uk/article/1309975/pumping-primary-sludge-under-difficult-circumstances | industry_media | 2xx | 200  | case:leiden-noord-wwtp-sludge-viscosity-2009 |
| 282 | https://pulsarlube.de/html/_skin/seil/files/Reducing%20Motor%20Bearing%20failure.pdf | manufacturer_article | 2xx | 200 redirect→https://www.kuipernet.com/images/bg.png | case:watts-bar-crd-fan-overgrease-2005 |
| 283 | https://rde24.ru/ | manufacturer_article | 2xx | 200  | case:rde-korolev-3400-805-2021 |
| 284 | https://rdegroup.ru/news/kapitalnyy-remont-nasosa-flygt-3400-835-v-servisnom-tsentre-rde-inzhiniring-/ | official_public | 2xx | 200  | case:rde-3400-835-2024 |
| 285 | https://rdegroup.ru/news/montazh-sistemy-kontrolya-i-zashchity-proizvodstva-rde-inzhiniring-ustanovlen-na-gkns-v-mineralnykh-/ | official_public | 2xx | 200  | case:rde-mineralnye-vody-3400-2023 |
| 286 | https://rdegroup.ru/news/servisnye-spetsialisty-rde-inzhiniring-otremontirovali-krupnogabaritnyy-nasos-flygt/ | official_public | 2xx | 200  | case:rde-gatchina-3531-865-overhaul-2024 |
| 287 | https://rdegroup.ru/news/v-servisnom-tsentre-rde-inzhiniring-byl-osushchestvlyen-kapitalnyy-remont-nasosa-flygt-3531-835-/ | official_public | 2xx | 200  | case:rde-3531-835-overhaul-2024 |
| 288 | https://rdegroup.ru/projects/kns-veshnyaki-vladychino/ | manufacturer_article | 2xx | 200  | case:rde-veshnyaki-vladychino-nz3531-project |
| 289 | https://rdegroup.ru/projects/montazh-sistemy-kontrolya-i-zashchity-na-nasos-flygt-/ | manufacturer_article | 2xx | 200  | case:rde-stavropol-3400-monitoring |
| 290 | https://rf.hangzhou.gov.cn/art/2022/3/24/art_1615419_58826864.html | official_public | 2xx | 200  | case:jiande-civil-defense-pump-discharge-pipe-fracture-2022 |
| 291 | https://sci-hub.st/downloads/2020-07-26/c4/johnson1992.pdf | journal_article | 受限 | 403  | case:skinner-belt-filter-1992 |
| 292 | https://servoeng.tistory.com/167 | industry_media | 网络异常 | — HEAD connection: [WinError 10054] 远程主机强迫关闭了一个现有的连接。 | case:danfoss-vlt2822-apartment-booster-black-screen-2026 |
| 293 | https://sl.jiangsu.gov.cn/art/2025/9/22/art_85834_11647986.html | journal_article | 网络异常 | — HEAD dns: [Errno 11001] getaddrinfo failed | case:jiangsu-water-screen-2025 |
| 294 | https://static1.tianyancha.com/czd_file/fs/c172980c-7286-4a9b-a2a7-70bc390343b4.pdf | official_web | 2xx | 200  | manual:surface-aerator-gsd |
| 295 | https://sthj.ln.gov.cn/sthj/hjgl/swrfz/lyskz/2E5D979CEF554B5CB76FF3D6A6A69078/index.shtml | official_public | 2xx | 200  | case:screw-conveyor-jinzhou-beikong-blade-break-2017 |
| 296 | https://swj.wuhan.gov.cn/tzdt/gzdt/202004/t20200426_1126681.html | official_public | 2xx | 200  | case:wuhan-yingwuhu-screen-overload-2018 |
| 297 | https://sx.qianlima.com/zbcontent-588267942.html | third_party_copy | 受限 | 419  | case:xi-feng-hang-2026 |
| 298 | https://villageoftahsis.com/wp-content/uploads/2024/05/June-42024-Regular-Council-Meeting-Minutes.pdf | official_public | 2xx | 200  | case:tahsis-lift-station-single-phase-2024 |
| 299 | https://wap.cinn.cn/p/W020210809546548075208.pdf | journal_article | 2xx | 200 redirect→https://h5.cinn.cn/davmu/share/ | case:hefei-zhuzhuanjing-wwtp-filter-press-2021 |
| 300 | https://waterprojectsonline.com/wp-content/uploads/case_studies/2019/Northumbrian-Seaham-Inlet-2019.pdf | official_public | 2xx | 200  | case:northumbrian-seaham-drum-screen-overload-2019 |
| 301 | https://wilcoxon.com/wp-content/uploads/2022/08/Cooling-Tower-Vibration-Monitoring-case-study-Aux-Sable-v2.pdf | manufacturer_article | 网络异常 | — HEAD timeout | case:aux-sable-cooling-tower-motor-reducer-bearing-2008 |
| 302 | https://wilo.com/us/en_us/About-Wilo/Case-Studies/The-City-of-Plant-City-Water-Reclamation-Facility/ | manufacturer_article | 2xx | 200  | case:plant-city-wilo-mixer-seal-moisture-2025 |
| 303 | https://woodequip.com/products/case-study-town-of-leesburg-va-water-treatment-plant/ | manufacturer_article | 2xx | 200  | case:netzsch-nemo-leesburg-vfd-start-2022 |
| 304 | https://worldgeothermal.org/pdf/IGAstandard/NZGW/2019/008.pdf | journal_article | 2xx | 200  | case:wayang-windu-cooling-tower-recirculation-2019 |
| 305 | https://www.360wenmi.com/f/cnkeyd6fwx6j.html | journal_article | 2xx | 200  | case:jiulishan-coal-prep-plate-break-2006<br>case:tianhong-coking-plate-leak-2008 |
| 306 | https://www.360wenmi.com/f/fileon37835v.html | journal_article | 2xx | 200  | case:tianhong-coking-plate-leak-2008 |
| 307 | https://www.a-bm.cn/st17777/DownLoadFile_7359_F.html | third_party_copy | 受限 | 403 redirect→https://img51.a-bm.cn/5/20130828/635133059857763321579.pdf | manual:decanter-fudi |
| 308 | https://www.a-bm.cn/st17777/Info_7359.html | third_party_copy | 2xx | 200  | manual:decanter-fudi |
| 309 | https://www.aquatechpumping.com/case-study/trunk-sewer-bypass-with-vertical-turbine-pumps | manufacturer_article | 2xx | 200  | case:toronto-trunk-sewer-bypass-air-entrapment |
| 310 | https://www.aqwater.com/web/?news_10/72894.html | official_public | 2xx | 200  | case:anqing-san-shuichang-vertical-mixer-motor-bearing-2023 |
| 311 | https://www.aqwater.com/web/?news_10/76866.html | official_public | 2xx | 200  | case:anqing-erchang-screw-pump-wear-2025 |
| 312 | https://www.aqwater.com/web/?news_10/77371.html | official_public | 2xx | 200  | case:anqing-no3-waterworks-pac-2025 |
| 313 | https://www.bestblower.com/archives/10444.html | industry_media | 2xx | 200  | case:jin-gong-jgr125-2021 |
| 314 | https://www.bestblower.com/archives/10554.html | manufacturer_article | 2xx | 200  | case:jingong-nitrogen-test-2018 |
| 315 | https://www.bestblower.com/archives/3887.html | manufacturer_article | 2xx | 200  | case:bkw-wulongkou-ventilation-retrofit |
| 316 | https://www.bestech.com.au/case-study/non-fouling-level-transmitter-lift-station-grease/ | manufacturer_article | 2xx | 200  | case:bestech-grease-level-2026 |
| 317 | https://www.bluetec.com.tr/wp-content/uploads/2024/03/KSB-Amaprop-Isletme-Talimati.pdf | third_party_copy | 2xx | 200  | manual:mixer-ksb-amaprop |
| 318 | https://www.cechina.cn/upload/article//18c10868-1f11-4f43-99c2-e46745dbddeb.pdf | industry_media | 受限 | 468  | case:leigang-sinter-conveyor-wear-2008 |
| 319 | https://www.ceeia.com/ewebeditor/uploadfile/2024122309440966317.pdf | journal_article | 2xx | 200  | case:zhang-hui-2024 |
| 320 | https://www.ceic.com/gjnyjtww/chnxgdt/201809/ffba879785344e06b34bb79960b6a15c.shtml | official_public | 2xx | 200  | case:shangwan-coal-mine-belt-filter-2018 |
| 321 | https://www.ceic.com/gjnyjtww/chnxgdt/201810/63265e8a60ff43158d93be0cf51661b3.shtml | official_public | 2xx | 200  | case:shangwan-coal-mine-belt-filter-2018 |
| 322 | https://www.ceic.com/gjnyjtww/chnxgdt/202008/3ecd2d22cfbd4dddb0e269e6fcb67858.shtml | official_public | 2xx | 200  | case:pingzhuang-yuanlutu-231-conveyor-runoff |
| 323 | https://www.ceic.com/gjnyjtww/chnyxfc/202005/05d43bda16c14b41865beaa8c91dbfdc.shtml | official_public | 2xx | 200  | case:huanghua-bq11-splice-bulge-2020 |
| 324 | https://www.ceic.com/gjnyjtww/chnyxfc/202505/ec1f0ae164794499b79bcff90ac6fc01.shtml | official_public | 2xx | 200  | case:nanxun-power-plant-air-solenoid-2025 |
| 325 | https://www.china-cdt.com/dtwz/xwzx/fddtr/2024/12/I1321798156941262848.html | official_public | 2xx | 200  | case:xuchang-longgang-sampling-belt-frozen-idler-2024 |
| 326 | https://www.china-cdt.com/dtwz/xwzx/sdbd/2026/5/I1501539586478702592.html | official_public | 2xx | 200  | case:datang-binchang-104-spillage-2026 |
| 327 | https://www.chinacaj.net/SBMT/201203/266671.pdf | journal_article | 2xx | 200  | case:shendong-upper-conveyor-impact-wear-2012 |
| 328 | https://www.chinamine-safety.gov.cn/zfxxgk/fdzdgknr/sgcc/sgalks/202107/t20210723_392765.shtml | official_public | 2xx | 200  | case:songzao-9-27-conveyor-fire-2021 |
| 329 | https://www.chinaqikan.com/thesis/view/1569596482 | journal_article | 受限 | 429  | case:xian-14th-reclaimed-water-plant-screw-press-clog-2025 |
| 330 | https://www.chinaqikan.com/thesis/view/2502856 | third_party_copy | 受限 | 429  | case:huangling-hr280-oil-leak-2019 |
| 331 | https://www.chinaqikan.com/thesis/view/2743554 | third_party_copy | 受限 | 429  | case:dongguan-fifth-waterworks-timer-relay-2015 |
| 332 | https://www.chinaqikan.com/thesis/view/2963477 | journal_article | 受限 | 429  | case:offshore-115-dehydration-screw-pump-bearing-seal-2018 |
| 333 | https://www.chinaqikan.com/thesis/view/4095278 | third_party_copy | 受限 | 429  | case:longgang-6-takeup-misalignment-2018 |
| 334 | https://www.chinaqikan.com/thesis/view/5139700 | journal_article | 受限 | 429  | case:netzsch-nemo-steel-wwtp-vfd-overcurrent-2021 |
| 335 | https://www.chinaqikan.com/thesis/view/5325490 | third_party_copy | 受限 | 429  | case:shi-yong-2021 |
| 336 | https://www.chinaqikan.com/thesis/view/5429153 | journal_article | 受限 | 429  | case:yang-honghui-2021 |
| 337 | https://www.chinaqikan.com/thesis/view/5470029 | journal_article | 受限 | 429  | case:huaneng-jingyuan-coal-conveyor-slip-2021 |
| 338 | https://www.chinaqikan.com/thesis/view/5702906 | third_party_copy | 受限 | 429  | case:leizhou-1000mw-hydraulic-check-butterfly-valve-2021 |
| 339 | https://www.chinaqikan.com/thesis/view/6077752 | journal_article | 受限 | 429  | case:shenhua-coal-liquefaction-andritz-filter-press-2022 |
| 340 | https://www.chinaqikan.com/thesis/view/6542446 | third_party_copy | 受限 | 429  | case:tangxia-wwtp-aeration-retrofit-2022 |
| 341 | https://www.chinaqikan.com/thesis/view/7269337 | third_party_copy | 受限 | 429  | case:wuhu-haichuang-flyash-lw580-feedpipe-2023 |
| 342 | https://www.chinaqikan.com/thesis/view/7564199 | journal_article | 受限 | 429  | case:taishan-crf-pump-overload-2023 |
| 343 | https://www.chinaqikan.com/thesis/view/7764700 | third_party_copy | 受限 | 429  | case:yuan-bao-guo-2023 |
| 344 | https://www.chinaqikan.com/thesis/view/7862727 | journal_article | 受限 | 429  | case:xinfeng-no2-wwtp-flowmaker-reverse-2023 |
| 345 | https://www.chinaqikan.com/thesis/view/8220279 | journal_article | 受限 | 429  | case:yuanjiacun-vpa2050-plate-fracture-2024 |
| 346 | https://www.chinaqikan.com/thesis/view/9041071 | journal_article | 受限 | 429  | case:teio-zdy-sichuan-zhongdian-fuxi-2025 |
| 347 | https://www.chinaqikan.com/thesis/view/9942472 | third_party_copy | 受限 | 429  | case:tangshan-sanyou-lubricant-temp-2026 |
| 348 | https://www.cincinnatifan.com/wp-content/uploads/2024/05/CF-23-IOM-2490.pdf | official_pdf | 2xx | 200  | manual:centrifugal-blower-cincinnati-4d |
| 349 | https://www.cncal.com/article/108913 | journal_article | 2xx | 200 redirect→https://cncal.com/article/108913 | case:lv-wei-shaftless-screw-idle-wear-2007 |
| 350 | https://www.controleng.com/facility-focuses-on-motors-to-prevent-energy-waste/ | industry_media | 受限 | 403  | case:sheboygan-indiana-lift-station-check-valve-2009 |
| 351 | https://www.cqswjt.cn/cms/channel/xmgg2xj/26676.htm | official_public | 2xx | 200  | case:cqswjt-wulong-np3171-2025 |
| 352 | https://www.cqvip.com/doc/conference/00090EGM55507JP1MFDO3JP1MNDO7J1Z | journal_article | 2xx | 200 redirect→https://www.cqvip.com/?serve=http://www.cqvip.com/doc/conference/00090EGM55507JP1MFDO3JP1MNDO7J1Z&appCode=101 | case:ksb-bengang-krtk150-2005 |
| 353 | https://www.cuwa.org.cn/category/zonghexinwen/16901.html | official_public | 2xx | 200  | case:wulumuqi-ganquanbao-clarifier-mixer-motor-bearing-2023 |
| 354 | https://www.cuwa.org.cn/category/zonghexinwen/23266.html | official_public | 2xx | 200  | case:wulumuqi-ganquanbao-pac-mixer-reducer-bearing-2024 |
| 355 | https://www.cz001.com.cn/article/127953 | industry_media | 2xx | 200  | case:weicun-waterworks-screw-pump-seal-2024 |
| 356 | https://www.cz001.com.cn/article/134916 | industry_media | 2xx | 200  | case:weicun-waterworks-screw-pump-seal-2024 |
| 357 | https://www.desmi.com/media/wy0jxqnh/t1743cn.pdf | official_pdf | 2xx | 200  | manual:desmi-xp |
| 358 | https://www.dkitnews.com/529362 | industry_media | 网络异常 | — HEAD timeout | case:gumi-dogae-drum-screen-gear-wear-2026 |
| 359 | https://www.docin.com/p-1073030105.html | journal_article | 2xx | 200  | case:puyang-wwtp-flygt-cycling-2014 |
| 360 | https://www.docin.com/p-801476541.html | journal_article | 2xx | 200  | case:puyang-wwtp-flygt-leakage-2013 |
| 361 | https://www.docin.com/touch_new/preview_new.do?id=1155149476 | third_party_copy | 2xx | 200 redirect→https://www.docin.com/p-1155149476.html | case:xianan-pump-station-hydraulic-check-butterfly-valve-2015 |
| 362 | https://www.docin.com/touch_new/preview_new.do?id=1360587164 | journal_article | 2xx | 200 redirect→https://jz.docin.com/p-1360587164.html | case:qingxi-top-cover-drainage-fuse-2002 |
| 363 | https://www.docin.com/touch_new/preview_new.do?id=1464242378 | journal_article | 2xx | 200 redirect→https://jz.docin.com/p-1464242378.html | case:rexa-s03-xiajiagang-thermal-relay-2011 |
| 364 | https://www.docin.com/touch_new/preview_new.do?id=188945390 | journal_article | 2xx | 200 redirect→https://www.docin.com/p-188945390.html | case:zouxian-power-plant-sludge-centrifuge-diff-low-2009 |
| 365 | https://www.docin.com/touch_new/preview_new.do?id=2246077280 | third_party_copy | 2xx | 200 redirect→https://www.docin.com/p-2246077280.html | manual:plate-filter-jingjin-kzg |
| 366 | https://www.docin.com/touch_new/preview_new.do?id=2707962345 | third_party_copy | 2xx | 200 redirect→https://www.docin.com/p-2707962345.html | manual:plate-filter-jingjin-kzg |
| 367 | https://www.docin.com/touch_new/preview_new.do?id=388918885 | journal_article | 2xx | 200 redirect→https://www.docin.com/p-388918885.html | case:fsr-tancheng-d60-backflow-2000 |
| 368 | https://www.docin.com/touch_new/preview_new.do?id=4161479478 | third_party_copy | 2xx | 200 redirect→https://www.docin.com/p-4161479478.html | case:xingtai-coal-prep-kx200-proximity |
| 369 | https://www.docin.com/touch_new/preview_new.do?id=4174518320 | third_party_copy | 2xx | 200 redirect→https://www.docin.com/p-4174518320.html | manual:penstock-weilian-qld |
| 370 | https://www.docin.com/touch_new/preview_new.do?id=4237258344 | third_party_copy | 2xx | 200 redirect→https://www.docin.com/p-4237258344.html | manual:penstock-weilian-qld |
| 371 | https://www.docin.com/touch_new/preview_new.do?id=4492434314 | journal_article | 2xx | 200 redirect→https://www.docin.com/p-4492434314.html | case:jiuquhe-lift-pump-impeller-wear-2020 |
| 372 | https://www.docin.com/touch_new/preview_new.do?id=4554739628 | journal_article | 2xx | 200 redirect→https://www.docin.com/p-4554739628.html | case:zhongtai-coking-quick-open-filter-press-2018 |
| 373 | https://www.docin.com/touch_new/preview_new.do?id=4556607273 | journal_article | 2xx | 200 redirect→https://www.docin.com/p-4556607273.html | case:chemical-plant-nm063by-mech-seal-2020 |
| 374 | https://www.docin.com/touch_new/preview_new.do?id=4563673016 | third_party_copy | 2xx | 200 redirect→https://www.docin.com/p-4563673016.html | case:dushanzi-petrochemical-sludge-centrifuge-vibration-2023 |
| 375 | https://www.docin.com/touch_new/preview_new.do?id=4725707896 | journal_article | 2xx | 200 redirect→https://www.docin.com/p-4725707896.html | case:nanchang-metro-submersible-pump-faults-2015 |
| 376 | https://www.docin.com/touch_new/preview_new.do?id=536047132 | journal_article | 2xx | 200 redirect→https://www.docin.com/p-536047132.html | case:xinjiang-huatai-filter-press-2012 |
| 377 | https://www.docin.com/touch_new/preview_new.do?id=738806731 | journal_article | 2xx | 200 redirect→https://www.docin.com/p-738806731.html | case:benxi-cold-rolling-filter-press-2013 |
| 378 | https://www.docin.com/touch_new/preview_new.do?id=740249591 | journal_article | 网络异常 | — HEAD timeout | case:shangjingtao-scraper-bolt-derail-2013 |
| 379 | https://www.docin.com/touch_new/preview_new.do?id=805228036 | journal_article | 2xx | 200 redirect→https://www.docin.com/p-805228036.html | case:xizhijiang-pump-station-hydraulic-butterfly-valve-2006 |
| 380 | https://www.dowater.com/jishu/2021-01-15/1558745.html | journal_article | 2xx | 200  | case:tongliao-jinmei-filter-cloth-2020 |
| 381 | https://www.durapump.co.uk/technical-support-resources/case-studies/tackling-costly-sewage-blockages-at-a-category-b-mens-prison/ | manufacturer_article | 网络异常 | — HEAD timeout | case:flygt-3127-dura-prison-blockage |
| 382 | https://www.dyzv-bearing.com/knowledgeshow.php?titleid=2771&pid=&name=%E8%BD%B4%E6%89%BF%E7%9F%A5%E8%AF%86 | manufacturer_article | 2xx | 200  | case:guangming-dairy-motor-fan-2011 |
| 383 | https://www.dyzv-bearing.com/knowledgeshow.php?titleid=9665&pid=6 | journal_article | 2xx | 200  | case:shida-shenghe-hwd100-40-bearing-gear-noise-2008 |
| 384 | https://www.ebaraeurope.com/wp-content/plugins/woocommerce-onpage/storage/cache/daa7a47e791500a126eb0cf3f08ae0ba6ebca7be.pdf/Manuale%20istruzioni%20DL-DLW-C-DML-DMLV-DS-DVS.pdf | official_pdf | 2xx | 200  | manual:ebara-dlwc |
| 385 | https://www.epa.ie/publications/compliance--enforcement/drinking-water/audit-reports/kildare/Rathangan-Audit-Report.pdf | official_public | 2xx | 200  | case:rathangan-wtp-chlorine-dosing-line-split-2020 |
| 386 | https://www.epa.ie/publications/compliance--enforcement/drinking-water/audit-reports/longford/Smear-WTP-(Gowna-PWS)-Audit-Report--14.05.21.pdf | official_public | 2xx | 200  | case:smear-wtp-gowna-coagulant-line-failure-2021 |
| 387 | https://www.epa.ie/publications/compliance--enforcement/drinking-water/audit-reports/mayo/Crossmolina-Audit-Report-04.12.2023.pdf | official_public | 2xx | 200  | case:grundfos-dda-crossmolina-chlorine-pump-low-diff-pressure-2023 |
| 388 | https://www.epa.ie/publications/compliance--enforcement/drinking-water/audit-reports/tipperary/Fethard-Regional-Audit-13-07-22.pdf | official_public | 2xx | 200  | case:grundfos-dda-fethard-pac-foot-valve-2022 |
| 389 | https://www.ewprocess.com/wp-content/uploads/Netzsch-BY-Manual.pdf | third_party_copy | 2xx | 200  | manual:netzsch-nemo-nm-by |
| 390 | https://www.franklinmiller.com/latest-news/super-shredder-rescue | manufacturer_article | 网络异常 | — HEAD connection: [WinError 10054] 远程主机强迫关闭了一个现有的连接。 | case:scotts-valley-wwtp-screw-pump-ragging-2025 |
| 391 | https://www.gdwsa.cn:2053/Item/13030.aspx | official_public | 2xx | 200  | case:zhuhai-xinqing-lift-pump-overheat-2020 |
| 392 | https://www.gotcorp.co.th/uploadfile/catalogue/202512275FCT6KYH.pdf | official_pdf | 2xx | 200  | manual:drum-screen-wastex-rds |
| 393 | https://www.grundfos.com/au/about-us/cases/Open-S-tube-impeller-eliminates-clogging-at-wastewater-station | manufacturer_article | 网络异常 | — HEAD timeout | case:grundfos-townsville-2024 |
| 394 | https://www.grundfos.com/ie/about-us/cases/one-small-box-saves-the-day-twice-in-pump-system-solution | manufacturer_article | 网络异常 | — HEAD timeout | case:rose-creek-voltage-imbalance-2016 |
| 395 | https://www.grundfos.com/my/about-us/cases/mitigating-persistent-clogging-challenges-at-plant-kxg-034 | manufacturer_article | 网络异常 | — HEAD timeout | case:grundfos-kxg034-2024 |
| 396 | https://www.grundfos.com/us/about-us/cases/solving-vapour-lock-issues-at-us-wastewater-treatment-plant | manufacturer_article | 网络异常 | — HEAD timeout | case:bjwsa-point-south-dda-vapor-lock-2022 |
| 397 | https://www.gsd.net.cn/bbs/forum.php?mod=viewthread&tid=461 | official_web | 2xx | 200  | manual:surface-aerator-gsd |
| 398 | https://www.gsd.net.cn/data/upload/file/20180727/1532656732914909.pdf | official_web | 2xx | 200  | manual:surface-aerator-gsd |
| 399 | https://www.gsd.net.cn/data/upload/file/20200927/1601184965454085.pdf | official_web | 2xx | 200  | manual:surface-aerator-gsd |
| 400 | https://www.gtjia.com/editor/uploadfile/%E5%AE%89%E9%92%A21%E5%8F%B7_2%E5%8F%B7%E9%AB%98%E7%82%89%E6%B0%B4%E6%B8%A3%E7%9A%AE%E5%B8%A6%E6%9C%BA%E7%9A%84%E6%94%B9%E8%BF%9B.pdf | journal_article | 2xx | 200  | case:ansteel-slag-conveyor-cleaner-2014 |
| 401 | https://www.gxqgps.com/html/news/gsdt/3629.html | industry_media | 2xx | 200  | case:shijiazhuang-fiber-2021 |
| 402 | https://www.h2o-china.com/news/365905.html | industry_media | 2xx | 200  | case:h2o-china-branch-in-impeller-2026 |
| 403 | https://www.h2o-china.com/paper/2517.html | journal_article | 2xx | 200  | case:bkw-shandong-wwtp-noise-2000 |
| 404 | https://www.h2o-china.com/paper/4315.html | journal_article | 2xx | 200  | case:xiangban-belt-filter-2002 |
| 405 | https://www.h2o-china.com/paper/6096.html | journal_article | 2xx | 200  | case:zhang-shuhong-2004 |
| 406 | https://www.h2o-china.com/paper/9184.html | industry_media | 网络异常 | — HEAD timeout | case:fsr-tongxiang-guoyuanqiao-2007 |
| 407 | https://www.h2o-china.com/paper/9876.html | journal_article | 2xx | 200  | case:shenyang-beibu-pcm-screw-pump-2008 |
| 408 | https://www.hannovermesse.de/apollo/hannover_messe_2025/obs/Binary/A1408504/BS.pdf | third_party_copy | 2xx | 200  | manual:mixer-hengfengtai |
| 409 | https://www.hbzhan.com/st46116/article_1198707.html | third_party_copy | 2xx | 200  | manual:ruke-drum-screen |
| 410 | https://www.hcbyjx.com/hangyexinwen/290.html | manufacturer_article | 2xx | 200  | case:hangzhou-xiangfu-waterworks-low-turbidity-2021 |
| 411 | https://www.hcbyjx.com/hangyexinwen/564.html | journal_article | 2xx | 200  | case:zhikai-lianyungang-lw760-bearing-noise-2021 |
| 412 | https://www.hcbyjx.com/hangyexinwen/755.html | manufacturer_article | 2xx | 200  | case:meishan-sc303-screw-press-2016 |
| 413 | https://www.hcbyjx.com/hangyexinwen/809.html | manufacturer_article | 2xx | 200  | case:shanghai-minhang-waterworks-differential-test |
| 414 | https://www.hcbyjx.com/hangyexinwen/819.html | manufacturer_article | 2xx | 200  | case:wenzhou-central-wwtp-overload-noise-2024 |
| 415 | https://www.hcbyjx.com/jishuzhici/1144.html | journal_article | 2xx | 200  | case:zhikai-urumqi-ptadiff-temperature-2021 |
| 416 | https://www.hcbyjx.com/jishuzhici/1154.html | journal_article | 2xx | 200  | case:zhikai-shenhua-lw760-differential-2021 |
| 417 | https://www.hcbyjx.com/jishuzhici/1194.html | journal_article | 2xx | 200  | case:zhikai-jianghan-lw450-clearance-vibration-2017 |
| 418 | https://www.hcbyjx.com/jishuzhici/1222.html | manufacturer_article | 2xx | 200  | case:luzhou-luth-screw-press-2024 |
| 419 | https://www.hcbyjx.com/jishuzhici/124.html | manufacturer_article | 2xx | 200  | case:westfalia-ucc450-motor-failure-2021 |
| 420 | https://www.hcbyjx.com/jishuzhici/1297.html | manufacturer_article | 2xx | 200  | case:shenyang-shengyuan-wwtp-blockage-2024 |
| 421 | https://www.hcbyjx.com/jishuzhici/145.html | journal_article | 2xx | 200  | case:zhikai-jinzhou-lw355-soft-joint-2011 |
| 422 | https://www.hcbyjx.com/jishuzhici/189.html | manufacturer_article | 2xx | 200  | case:hebei-shenghua-lw720a-pvc-overload-2009 |
| 423 | https://www.hcbyjx.com/jishuzhici/63.html | manufacturer_article | 2xx | 200  | case:meishan-sc303-screw-press-2016 |
| 424 | https://www.hcbyjx.com/jishuzhici/71.html | manufacturer_article | 2xx | 200  | case:beikouquan-oilfield-sludge-decanter-2021 |
| 425 | https://www.hnhu.cbpt.cnki.net/WKD/WebPublication/wkTextContent.aspx?colType=4&st=06&yt=2009 | journal_article | 网络异常 | — HEAD tls: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: Hostname mismatch, certificate is not valid for 'www.hnhu.cbpt.cnki.net'. (_ssl.c:1032) | case:liang-duo-lan-2009 |
| 426 | https://www.hnstjt.com.cn/detail?id=6251 | official_public | 网络异常 | — HEAD tls: [SSL: UNSAFE_LEGACY_RENEGOTIATION_DISABLED] unsafe legacy renegotiation disabled (_ssl.c:1032) | case:sanhe-waterworks-diaphragm-pump-vent-2023 |
| 427 | https://www.hnstjt.com.cn/detail?id=7665 | official_public | 网络异常 | — HEAD tls: [SSL: UNSAFE_LEGACY_RENEGOTIATION_DISABLED] unsafe legacy renegotiation disabled (_ssl.c:1032) | case:weihui-tangzhuang-surface-aerator-motor-burn-2024 |
| 428 | https://www.huangbengdlg.com/fuwuxiaotieshi/1076.html | manufacturer_article | 2xx | 200  | case:huangbeng-shanxi-wwtp-pressure-joint-2020 |
| 429 | https://www.huangbengdlg.com/fuwuxiaotieshi/1080.html | manufacturer_article | 2xx | 200  | case:huangbeng-shandong-wwtp-stator-carbonized-2020 |
| 430 | https://www.huangbengdlg.com/fuwuxiaotieshi/1087.html | manufacturer_article | 2xx | 200  | case:huangbeng-shandong-idle-hardening-2021 |
| 431 | https://www.huangbengdlg.com/fuwuxiaotieshi/1092.html | manufacturer_article | 2xx | 200  | case:huangbeng-harbin-leachate-priming-2021 |
| 432 | https://www.huangbengdlg.com/fuwuxiaotieshi/1095.html | manufacturer_article | 2xx | 200  | case:huangbeng-shaanxi-reverse-wiring-2022 |
| 433 | https://www.huangbengdlg.com/fuwuxiaotieshi/1096.html | manufacturer_article | 2xx | 200  | case:huangbeng-hunan-wwtp-dry-run-2022 |
| 434 | https://www.huangbengdlg.com/fuwuxiaotieshi/1106.html | manufacturer_article | 2xx | 200  | case:huangbeng-shandong-wwtp-noise-dry-run-2023 |
| 435 | https://www.huangbengdlg.com/fuwuxiaotieshi/1107.html | manufacturer_article | 2xx | 200  | case:huangbeng-ningxia-energy-crystal-blockage-2024 |
| 436 | https://www.huangbengdlg.com/fuwuxiaotieshi/1164.html | manufacturer_article | 2xx | 200  | case:huangbeng-jiangsu-wwtp-dry-run-2025 |
| 437 | https://www.huizhouwater.cn/default.aspx?id=225&pageType=detail&pageid=3 | official_public | 2xx | 200  | case:huizhou-tonghu-water-plant-impeller-fracture-2018 |
| 438 | https://www.hunantoday.cn/news/xhn/202310/18835535.html | industry_media | 2xx | 200  | case:yuanling-waterworks-phase-reversal-2023 |
| 439 | https://www.hzairport.com/party/detail/id/6365.html | official_public | 2xx | 200  | case:hangzhou-xiaoshan-airport-gate-valve-2025 |
| 440 | https://www.hzzk.gov.cn/bmpd/cxjshzhzfj/tzgg/content/post_5805192.html | official_public | 2xx | 200  | case:li-lin-wwtp-2026 |
| 441 | https://www.jjmjs.com.cn/cn/article/pdf/preview/10.13226/j.issn.1006-6772.2012.05.033.pdf | journal_article | 2xx | 200 redirect→https://jjmjs.com.cn/captcha/page?lang=cn | case:guqiao-209-210-pulley-lagging-slip-2012 |
| 442 | https://www.jjmjs.com.cn/cn/article/pdf/preview/491050.pdf | journal_article | 2xx | 200  | case:shendong-meizhiyou-cleaner-2023 |
| 443 | https://www.jlsy.gov.cn/xxgk/gzbm/gysyj/gkml/201812/t20181228_305674.html | official_public | 2xx | 200  | case:songyuan-jiangbei-wwtp-scraper-bracket-bolt-2018 |
| 444 | https://www.jnkgjtnews.com/info/1013/48603.htm | official_public | 2xx | 200  | case:yongdingzhuang-34-head-pulley-offset-2026 |
| 445 | https://www.jnkgjtnews.com/info/1013/52478.htm | official_public | 2xx | 200  | case:changshun-tail-belt-age-hardening-2026 |
| 446 | https://www.jsjs1982.com/portal/article/index.html?id=1452 | journal_article | 2xx | 200  | case:xiaolan-waterworks-b353p-pac-2019 |
| 447 | https://www.jsjs1982.com/portal/article/index.html?id=3704 | journal_article | 2xx | 200  | case:shanghai-waterworks-screw-wear-2025 |
| 448 | https://www.jsjs1982.com/portal/article/index.html?id=588 | journal_article | 2xx | 200  | case:guanlan-xikeng-waterworks-sludge-screw-buildup-2021 |
| 449 | https://www.jsjs1982.com/upload/portal/20230213/f2e85f96ef432fda2ea0e1b4cae43459.pdf | journal_article | 2xx | 200  | case:guanlan-xikeng-waterworks-sludge-screw-buildup-2021 |
| 450 | https://www.jsme.or.jp/dmc/uploads/sites/40/2024/04/828_E_final_HP.pdf | official_public | 网络异常 | — HEAD timeout | case:jingong-jsme-roots-base-vibration-2024 |
| 451 | https://www.jtekt-fluid.co.jp/blog/2026032411531816.html | industry_media | 网络异常 | — HEAD tls: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: unable to get local issuer certificate (_ssl.c:1032) | case:jtekt-hydraulic-pump-reverse-rotation-2026 |
| 452 | https://www.jxhchb.com/contents/35/20861.html | official_public | 2xx | 200  | case:jiangxi-hongcheng-daosan-aerator-bearing-2025 |
| 453 | https://www.jxyj1978.com/cn/article/pdf/preview/67cda4e9-474f-4f8c-a2e8-62e642474646.pdf | journal_article | 网络异常 | — HEAD tls: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: Hostname mismatch, certificate is not valid for 'www.jxyj1978.com'. (_ssl.c:1032) | case:biogas-top-entry-mixer-overload-2025 |
| 454 | https://www.kaopu369.com/6495.html | manufacturer_article | 404/410 | 404 redirect→https://kaopu369.com/6495.html | case:kaopu-bkw-2026 |
| 455 | https://www.kemira.com/company/media/newsroom/news/vast-improvement-in-sludge-dewatering-through-chemistry-and-smart-technology/ | official_public | 2xx | 200 redirect→https://www.kemira.com/news-and-stories/newsroom/news/vast-improvement-in-sludge-dewatering-through-chemistry-and-smart-technology/ | case:villagecreek-belt-filter-2014 |
| 456 | https://www.kns.org/files/pre_paper/14/616%EB%B0%95%EC%9A%A9%EC%B2%A0.pdf | journal_article | 2xx | 200  | case:hanaro-cooling-fan-vibration-2007 |
| 457 | https://www.ksb.com/en-cl/lc/products/mixer/special/amamix/A09A | official_pdf | 5xx | 503  | manual:mixer-ksb-amamix |
| 458 | https://www.ksb.com/en-us/know-how/magazine/news-on-applications/pukekohe | manufacturer_article | 5xx | 503  | case:ksb-pukekohe-krt-2025 |
| 459 | https://www.ksb.com/fi-fi/magazine/news-on-applications/pumpingstation-altenstadt | manufacturer_article | 5xx | 503  | case:ksb-altenstadt-wwtp-vibration-2025 |
| 460 | https://www.ksb.com/pt-pt/empresa/imprensa/arquivo/arquivo-2018/consultorio-bomba-submersivel-parte-o-veio | industry_media | 5xx | 503  | case:ksb-amarex-krt-shaft-break-2018 |
| 461 | https://www.ksb.com/zh-cn/lc/%e4%ba%a7%e5%93%81/b%c3%a8ng/qi%c3%a1nshu%c7%90b%c3%a8ng/amarex-ns/A31A | official_pdf | 5xx | 503  | manual:ksb-amarex-ns |
| 462 | https://www.ksb.com/zh-cn/lc/-/beng/qianshuibeng/amarex-ns/A31A | official_pdf | 5xx | 503  | manual:ksb-amarex-n |
| 463 | https://www.lenntech.com/Data-sheets/Flygt-N-3001-L.pdf | third_party_copy | 2xx | 200  | manual:flygt-3531 |
| 464 | https://www.lhhd.net/Index/NewsInfoDetails.aspx?NewsID=22cda28aa9db4dc39e06888b9200296d | official_public | 2xx | 200  | case:luoyang-hongxing-cooling-water-butterfly-valve-2024 |
| 465 | https://www.lianchengpumps.com/uploads/5e2d5285.pdf | official_pdf | 2xx | 200  | manual:liancheng-wq2 |
| 466 | https://www.lianchengpumps.com/uploads/77af1dad.pdf | official_pdf | 2xx | 200  | manual:liancheng-wqx |
| 467 | https://www.manuallib.com/download/2023-10-30/%E6%B0%94%E6%82%AC%E6%B5%AE%E7%A6%BB%E5%BF%83%E9%BC%93%E9%A3%8E%E6%9C%BA%E4%BD%BF%E7%94%A8%E6%89%8B%E5%86%8C.pdf | third_party_copy | 受限 | 403  | manual:centrifugal-blower-zturbo-b |
| 468 | https://www.manuallib.com/download/manuals/CD311298625A281A8BB0887AB9BE2C73.pdf | third_party_copy | 受限 | 403  | manual:baishide-bkw |
| 469 | https://www.manualslib.com/manual/1307031/Flygt-3202.html | third_party_copy | 受限 | 403  | manual:flygt-3202 |
| 470 | https://www.manualslib.com/manual/2317796/Ksb-Amaprop-Gdstp-24130-Man-0004-P1.html | third_party_copy | 受限 | 403  | manual:mixer-ksb-amaprop |
| 471 | https://www.martinsprocket.com/docs//safety/material%20handling/7_belt%20conveyor%20%20safety%20&%20installation%20instructions/belt-conveyor-iom.pdf | official_pdf | 2xx | 200  | manual:belt-conveyor-martin |
| 472 | https://www.mhgz.chinajournal.net.cn/WKB2/WebPublication/wkTextContent.aspx?colType=4&st=01&yt=2020 | journal_article | 网络异常 | — HEAD tls: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: Hostname mismatch, certificate is not valid for 'www.mhgz.chinajournal.net.cn'. (_ssl.c:1032) | case:tongliao-jinmei-filter-cloth-2020 |
| 473 | https://www.mycoal.cn/news/202508/1095605.html | industry_media | 404/410 | 404  | case:dongtan-east-belt-idler-retrofit-2025 |
| 474 | https://www.nbpump.cn/uploads/attach/20261211/6b1b9ecbdd8bb.pdf | official_pdf | 2xx | 200  | manual:cnp-wq |
| 475 | https://www.njbyg.com/news/2919.html | manufacturer_article | 404/410 | 404 redirect→https://www.njbyg.com/404.html | case:nanjing-flygt-2021 |
| 476 | https://www.nov.com/-/media/nov/files/products/caps/fluid-motion-solutions/iom-manuals/manual-41601-gta-gtl-gtnt-style-agitators.pdf | official_pdf | 2xx | 200 redirect→https://assets.nov.com/NCP4N68N/at/pkx57xfcfgv5fw8hh885k5q/Manual_41601_GTA_GTL_GTNT_Style_Agitators.pdf | manual:mixer-chemineer-gta-gtl-gtnt |
| 477 | https://www.nrc.gov/docs/ML1725/ML17252A195.pdf | official_public | 受限 | 403  | case:dresden-nuclear-valve-motor-overvoltage-1976 |
| 478 | https://www.nrc.gov/docs/ML2014/ML20148R237.pdf | official_public | 受限 | 403  | case:waterford3-dry-cooling-tower-fan-bolt-1988 |
| 479 | https://www.nrc.gov/docs/ML2021/ML20215C544.pdf | official_public | 受限 | 403  | case:vogtle-containment-cooler-fan-grease-1986 |
| 480 | https://www.oajrc.org/FileUpload/PdfFile/ff592bd1c9e0464da4184d31b72e23c7.pdf | journal_article | 网络异常 | — HEAD timeout | case:miao-ping-2023 |
| 481 | https://www.oydbearing.com/news/knowledgePage/7860 | journal_article | 2xx | 200  | case:kang-ning-2016 |
| 482 | https://www.oydbearing.com/news/knowledgePage/8728 | journal_article | 2xx | 200  | case:sinopec-shanghai-ethylene-sl98-reducer-gear-2012 |
| 483 | https://www.pompdirect-producten.nl/uploads/downloads/flygt-n3085-handleiding.pdf | third_party_copy | 2xx | 200  | manual:flygt-3085 |
| 484 | https://www.prominent.ch/resources/OperatingInstructions/English/9543/985908-BA-SI-088-01-19-EN-Motorpump-Sigma-2-S2Ba-EN.pdf | official_pdf | 2xx | 200  | manual:prominent-sigma2-s2ba |
| 485 | https://www.prominent.com/resources/OperatingInstructions/English/9543/985908-BA-SI-063-01-14-EN-Motorpumpe-Sigma-2-S2Ba-EN.pdf | official_pdf | 2xx | 200  | manual:prominent-sigma2-s2ba |
| 486 | https://www.prominent.de/resources/OperatingInstructions/Chinese/14773/984282-BA-SI-025-07-22-ZH-Sigma-2-Basis-ZH.pdf | official_pdf | 2xx | 200  | manual:prominent-sigma2-s2ba |
| 487 | https://www.prosocius-assainissement.com/blog/realisations/courtry-depannage-reparation-pompe-relevage-reseau-eaux-pluviales-maison/ | manufacturer_article | 受限 | 403  | case:courtry-float-jam-2026 |
| 488 | https://www.pumps.org/2021/06/15/sometimes-old-pumps-dont-just-sound-old/ | industry_media | 2xx | 200  | case:englewood-mclellan-pump-noise-2021 |
| 489 | https://www.pumpsandsystems.com/peristaltic-pumps-solve-ferric-sulfate-clogging-problems | industry_media | 受限 | 403  | case:maple-lodge-stp-ferric-dosing-clogging-2016 |
| 490 | https://www.pumpsandsystems.com/replacement-submersible-pumps-increase-lift-station-efficiency | industry_media | 受限 | 403  | case:thief-river-falls-lift-station-bearing-2013 |
| 491 | https://www.pumpsebara.com/wp-content/uploads/DKEU-DKEXU_iom.pdf | official_pdf | 2xx | 200  | manual:ebara-dkeu-dkexu |
| 492 | https://www.renrendoc.com/paper/198425296.html | third_party_copy | 2xx | 200  | manual:plate-filter-jingjin-kzg |
| 493 | https://www.renrendoc.com/paper/216187759.html | journal_article | 2xx | 200  | case:fsr-panzhihua-qt3l64wc-2012 |
| 494 | https://www.resources.nsw.gov.au/sites/default/files/2021-11/DOC21-800084-IIR-Worker-suffers-serious-injuries-after-falling-into-conveyor-chute_F.pdf | official_public | 2xx | 200 redirect→https://www.resources.nsw.gov.au/sites/default/files/2026-07/iir-21-11-worker-suffers-serious-injuries-after-falling-into-conveyor-chute.pdf | case:thuddungra-ps25-chute-blockage-2023 |
| 495 | https://www.resources.nsw.gov.au/sites/default/files/2023-05/investigation-report-into-the-serious-injury-of-a-worker-at-thuddungra-mine.pdf | official_public | 2xx | 200  | case:thuddungra-ps25-chute-blockage-2023 |
| 496 | https://www.riversideiowa.gov/files/meetings/2023-04-17_packet_7841.pdf | official_public | 2xx | 200  | case:flygt-3153-riverside-wwtp-wear-2023 |
| 497 | https://www.riversideiowa.gov/files/meetings/2023-05-15_packet_8388.pdf | official_public | 2xx | 200  | case:flygt-3153-riverside-wwtp-wear-2023 |
| 498 | https://www.riversideiowa.gov/files/meetings/2023-06-05_packet_7523.pdf | official_public | 2xx | 200  | case:flygt-3153-riverside-wwtp-wear-2023 |
| 499 | https://www.riversideiowa.gov/files/meetings/2023-09-05_packet_4648.pdf | official_public | 2xx | 200  | case:flygt-3153-riverside-wwtp-wear-2023 |
| 500 | https://www.rotary-blower.com/24666.html | manufacturer_article | 2xx | 200  | case:jingong-baosi-2021 |
| 501 | https://www.rotary-blower.com/25664.html | manufacturer_article | 2xx | 200  | case:jingong-jgr-oil-leak-2021 |
| 502 | https://www.safehoo.com/Case/Case/Drowned/201909/1577632.shtml | official_public | 2xx | 200  | case:shenyang-xinwuai-pump-station-closed-gate-2017 |
| 503 | https://www.safehoo.com/Case/Case/Machine/201903/1555643.shtml | industry_media | 2xx | 200  | case:safehoo-dingpai-pump-2019 |
| 504 | https://www.safehoo.com/Env/Tech/water/201501/379157_2.shtml | industry_media | 2xx | 200  | case:wunan-wwtp-open-phase-2015 |
| 505 | https://www.sc.sgcc.com.cn/html/main/col37/2025-12/29/20251229144211043116019_1.html | official_public | 2xx | 200  | case:guowang-manao-irrigation-contactor-2025 |
| 506 | https://www.sdblower.com/archives/25716.html | manufacturer_article | 5xx | 502  | case:sdblower-safety-valve-2021 |
| 507 | https://www.seepex.com/en-nam/products/pump-systems/sct-autoadjust/ | manufacturer_article | 2xx | 200  | case:gelsenkirchen-picksmuehlenbach-bn-wear |
| 508 | https://www.sevnz.com/storage/6414/files/20181120/20181120153318_24509.pdf | official_pdf | 2xx | 200  | manual:jingong-jgr |
| 509 | https://www.sulzer.com/-/media/files/products/pumps/submersible-pumps/product-information/submersible-heavy-duty-pumps/submersible-sewage-pump-type-abs-xfp/manuals/xfp_pe1_pe3_installation_operating_and_maintenance_instructions.pdf?sc_lang=en | official_pdf | 2xx | 200  | manual:abs-xfp-pe1-pe3 |
| 510 | https://www.sulzer.com/en/-/media/files/products/submersible-mixers/case-studies/sulzer_mixers_designed_to_tackle_digested_sludge_a10289.pdf | manufacturer_article | 2xx | 200  | case:sulzer-crispijana-rw6533-bearing-burnout-2019 |
| 511 | https://www.sulzer.com/en/-/media/files/products/submersible-mixers/submersible-mixer-type-abs-rw/manuals/rw400_650_ng_rcp400_500_ng_installation_and_operating_instructions.pdf | official_pdf | 2xx | 200  | manual:abs-rw400-650-ng |
| 512 | https://www.sulzer.com/en/shared/case-studies | manufacturer_article | 404/410 | 404 redirect→https://www.sulzer.com/shared/system/404-error?item=%2fshared%2fcase-studies+(route%3a+%7b*pathInfo%7d)&user=extranet%5cAnonymous&site=global | case:sulzer-xfp-downtime-contrablock-2025 |
| 513 | https://www.sulzer.com/en/shared/case-studies/cutting-pump-downtime | manufacturer_article | 2xx | 200  | case:sulzer-xfp-downtime-contrablock-2025 |
| 514 | https://www.sulzer.com/en/shared/case-studies/reduce-downtime-at-water-utility | manufacturer_article | 2xx | 200  | case:sulzer-winslow-xfp100g-xfp150e-2014 |
| 515 | https://www.sulzer.com/en/shared/case-studies/sulzer-mixers-designed-to-tackle-digested-sludge | manufacturer_article | 2xx | 200  | case:sulzer-crispijana-rw6533-bearing-burnout-2019 |
| 516 | https://www.sulzer.com/germany/-/media/files/products/pumps/submersible-pumps/case-studies/blockagefrequencydrops_a10145.pdf?sc_lang=en&la=en | manufacturer_article | 2xx | 200  | case:sulzer-kaimai-xfp100e-2013 |
| 517 | https://www.sulzer.com/norway/-/media/files/products/pumps/submersible-pumps/case-studies/sulzerpumpsreducedowntime_a10140.pdf?sc_lang=en | manufacturer_article | 2xx | 200  | case:sulzer-winslow-xfp100g-xfp150e-2014 |
| 518 | https://www.sulzer.com/zh-cn/-/media/files/products/pumps/drainage-pumps/product-information/manuals/starting-and-operating-instructions-j4_j7_js4_js7_js8_.pdf | official_pdf | 2xx | 200  | manual:sulzer-j-series |
| 519 | https://www.sulzer.com/zh-cn/-/media/files/products/pumps/submersible-pumps/product-information/submersible-heavy-duty-pumps/submersible-sewage-pump-type-abs-xfp/manuals/xfp_pe1_pe3_installation_operating_and_maintenance_instructions.pdf?sc_lang=zh-cn | official_pdf | 2xx | 200  | manual:abs-xfp-pe1-pe3 |
| 520 | https://www.tasman.govt.nz:443/document/serve/Report%20Failure%20of%20Reticulation%20Systems%20Over%20The%20Christmas%20Period.pdf?DocID=16214 | official_public | 2xx | 200 redirect→https://tasmandc-publicdocs.azurewebsites.net/api/doc/C8F82D29/16214 | case:tapu-bay-pump-station-riser-2005 |
| 521 | https://www.tscfjt.com/news/792.html | official_public | 2xx | 200  | case:tangshan-runtao-blower-bearing-2025 |
| 522 | https://www.wastex.co.th/uploadfile/files/product/26b2bb1b51a11e5d7e2dcf247e6729c4.pdf | official_pdf | 2xx | 200  | manual:drum-screen-wastex-rds |
| 523 | https://www.waternc.com/NewsCenter/Detail/872828412271068/2463500557239660 | official_public | 2xx | 200  | case:taihe-wwtp-pump-coupling-loose-2025 |
| 524 | https://www.wateronline.com/doc/how-to-bring-quiet-to-pump-and-pipeline-systems-0001 | industry_media | 2xx | 200  | case:greifswald-wwtp-pipeline-vibration-2025 |
| 525 | https://www.waterworld.com/home/article/16189776/pumps-provide-lifecycle-energy-savings-for-resort-town | industry_media | 受限 | 403  | case:lake-george-oversized-pump-vibration-2008 |
| 526 | https://www.waterworld.com/wastewater/article/16193033/pump-upgrade-resolves-shaking-leaking-seal-problems | industry_media | 受限 | 403  | case:williams-monaco-wwtp-bearing-wear-2012 |
| 527 | https://www.watson-marlow.com/en-us/water-wastewater/case-studies/long-life-bredel-hose-pumps-thickened-sludge/ | manufacturer_article | 受限 | 403  | case:terneuzen-wwtp-pcp-backpressure |
| 528 | https://www.workercn.cn/papers/grrb/2017/01/21/3/news-3.html | journal_article | 2xx | 200  | case:yangzi-petrochemical-830-bearing-2017 |
| 529 | https://www.wwdmag.com/collection-systems/article/10933384/flygt-a-xylem-brand-pumps-pumps-help-south-carolina-district-go-from-rags-to-riches | industry_media | 受限 | 403  | case:wwdmag-flygt-james-island-2015 |
| 530 | https://www.wwdmag.com/collection-systems/article/10936549/wet-well-wonder | industry_media | 受限 | 403  | case:xylem-columbus-oars-np3306-715-2017 |
| 531 | https://www.wwdmag.com/collection-systems/article/10994018/flygt-a-xylem-brand-no-compromise-on-reliability-a-wwtp-turns-on-a-dime | industry_media | 受限 | 403  | case:wwdmag-flygt-ottawa-2020 |
| 532 | https://www.wwdmag.com/wastewater-treatment/article/10940325/solving-clogging-issues-in-wastewater-pumps | industry_media | 受限 | 403  | case:wwdmag-grundfos-2015 |
| 533 | https://www.wzgytz.com/wap/art/art_1409511454875648/art_1427705677094912.html | industry_media | 2xx | 200  | case:flygt-3127-wenzhou-feiyun-pipe-repair |
| 534 | https://www.xazls.com/html/wenhuashenghuo/648.html | official_public | 2xx | 200  | case:xian-qujiang-waterworks-scraper-washer-2014 |
| 535 | https://www.xiaoxianmi.cn/4919.html | manufacturer_article | 网络异常 | — HEAD timeout | case:magang-xmk560-filter-press-pressure-2022 |
| 536 | https://www.xiaoxianmi.cn/8968.html | journal_article | 网络异常 | — HEAD timeout | case:baode-coal-prep-andritz-filter-press-2016 |
| 537 | https://www.xiaoxianmi.cn/en/3827.html | journal_article | 网络异常 | — HEAD timeout | case:daqing-acrylic-filter-press-hydraulic-2006 |
| 538 | https://www.xylem.com/en-kw/resources/blog-posts/making-waves/historic-project-linking-rome-and-vatican-city-uses-advanced-technology-to-keep-water-flowing/ | manufacturer_article | 2xx | 200  | case:xylem-rome-vatican-3315-2024 |
| 539 | https://www.xylem.com/en-ph/products--services/pumps-packaged-pump-systems/pumps/submersible-pumps/wastewater-pumps/n-technology-pumps/n-3531/ | third_party_copy | 2xx | 200  | manual:flygt-3531 |
| 540 | https://www.xylem.com/en-uk/resources/case-studies/xylem-as-turnkey-contractor-bromstensstaden/ | manufacturer_article | 2xx | 200  | case:xylem-bromstensstaden-3301 |
| 541 | https://www.xylem.com/en-us/making-waves/water-utilities-news/xylem-solves-vibration-problem-in-wastewater-pumping-station/ | manufacturer_article | 2xx | 200  | case:hardenberg-de-aak-pump-vibration-2020 |
| 542 | https://www.xylem.com/en-us/resources/case-studies/flygt-columbus-oh-case-study/ | industry_media | 2xx | 200  | case:xylem-columbus-oars-np3306-715-2017 |
| 543 | https://www.xylem.com/en-us/resources/case-studies/usa-new-york-flygt-godwin-bypass-system-at-onondaga-county-pump-station/ | manufacturer_article | 2xx | 200  | case:xylem-onondaga-n3312-2018 |
| 544 | https://www.xylem.com/en-us/resources/case-studies/xylems-quick-response-restores-critical-water-supply-to-north-carolina-community-during-covid-19-outbreak/ | manufacturer_article | 2xx | 200  | case:xylem-north-carolina-3231-2020 |
| 545 | https://www.xylem.com/en-vi/products--services/pumps-packaged-pump-systems/pumps/submersible-pumps/wastewater-pumps/n-technology-pumps/n-3400/ | third_party_copy | 2xx | 200 redirect→https://www.xylem.com:443/en-029/products--services/pumps-packaged-pump-systems/pumps/submersible-pumps/wastewater-pumps/n-technology-pumps/n-3400/ | manual:flygt-3400 |
| 546 | https://www.xylem.com/en-vi/resources/case-studies/rented-pump-system-supports-major-scottish-water-refurbishment/ | manufacturer_article | 2xx | 200 redirect→https://www.xylem.com:443/en-029/resources/case-studies/rented-pump-system-supports-major-scottish-water-refurbishment/ | case:xylem-scottish-water-3400-2025 |
| 547 | https://www.xylem.com/siteassets/about-xylem/newsroom/events/weftec/2020/case-stories/docs/xrscs009_la_bypass_2020.pdf | journal_article | 2xx | 200  | case:xylem-los-angeles-3531-bypass-2020 |
| 548 | https://www.xylem.com/siteassets/support/case-studies/case-studies-pdf/bringing-pumping-efficiency-beyond-par-847.pdf | manufacturer_article | 2xx | 200  | case:xylem-northumbrian-n3202 |
| 549 | https://www.xylem.com/siteassets/support/case-studies/case-studies-pdf/fcs264_flygt_kearny_nj_case_story_sm.pdf | manufacturer_article | 2xx | 200  | case:xylem-kearny-3306-3312-2017 |
| 550 | https://www.xylem.com/siteassets/support/case-studies/case-studies-pdf/xylem-rental-solutions_electric-pump-provides-server-bypass-solution_columbia-tn_case-study.pdf | manufacturer_article | 2xx | 200  | case:xylem-columbia-n3312-2021 |
| 551 | https://www.xylem.com/zh-cn/resources/case-studies/flygt-horizontal-dry-pit-manitoba-ab/ | manufacturer_article | 2xx | 200  | case:xylem-swan-river-3171-2015 |
| 552 | https://www.ybqysw.com/show-8-1527-1.html | official_public | 网络异常 | — HEAD timeout | case:yibin-check-valve-2015 |
| 553 | https://www.ybqysw.com/show-8-2340-1.html | official_public | 网络异常 | — HEAD timeout | case:yibin-4th-waterworks-scraper-motor-line-2017 |
| 554 | https://www.ybqysw.com/show-8-6512-1.html | official_public | 网络异常 | — HEAD timeout | case:yibin-qingyuan-no5-waterworks-solenoid-valve-2023 |
| 555 | https://www.yeyaziyuan.com/public/uploads/journal/ercdoxgeyqq.pdf | journal_article | 网络异常 | — HEAD tls: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: certificate has expired (_ssl.c:1032) | case:kelamayi-petrochemical-filter-press-2012 |
| 556 | https://www.yiyang.gov.cn/yycg/2747/2748/content_2141322.html | official_public | 2xx | 200  | case:yiyang-zilongjun-2025 |
| 557 | https://www.zakany.com/SEEPEX/assets/pdf/digitalizalodik-a-varosi-szennyvizkezeles-csee-sctaa-picksmu-73.pdf | manufacturer_article | 2xx | 200  | case:gelsenkirchen-picksmuehlenbach-bn-wear |
| 558 | https://www.zkseparation.com/manual/ | official_web | 2xx | 200  | manual:decanter-zhikai |
| 559 | https://www.zkseparation.com/manual/decanter/op.html | official_web | 2xx | 200  | manual:decanter-zhikai |
| 560 | https://xuanmeijishu.com/cn/article/pdf/preview/10.16447/j.cnki.cpt.2013.04.011.pdf | journal_article | 2xx | 200 redirect→https://www.xuanmeijishu.com/captcha/page?lang=cn | case:tianzhuang-coal-prep-filter-press-2013 |
| 561 | https://xuanmeijishu.com/cn/article/pdf/preview/10.16447/j.cnki.cpt.2015.04.017.pdf | journal_article | 2xx | 200 redirect→https://www.xuanmeijishu.com/captcha/page?lang=cn | case:jisan-conveyor-chute-wear-2015 |
| 562 | https://xylrus.com/docs/instruktsii/ | third_party_copy | 2xx | 200  | manual:flygt-3531 |
| 563 | https://xylrus.com/upload/medialibrary/99f/dm1xm0ec6bkf38diapbp828v1vd7vhrr/%D0%98%D0%BD%D1%81%D1%82%D1%80%D1%83%D0%BA%D1%86%D0%B8%D1%8F%20%D0%BF%D0%BE%20%D0%BC%D0%BE%D0%BD%D1%82%D0%B0%D0%B6%D1%83%20%D0%B8%20%D1%8D%D0%BA%D1%81%D0%BF%D0%BB%D1%83%D0%B0%D1%82%D0%B0%D1%86%D0%B8%D0%B8%20Flygt%203531.pdf | third_party_copy | 2xx | 200  | manual:flygt-3531 |
| 564 | https://yalu-lib.ynu.edu.cn/article/detail.aspx?id=21278813 | journal_article | 受限 | 403  | case:tongling-copper-sulfuric-cooling-tower-drift-2021 |
| 565 | https://yalu-lib.ynu.edu.cn/article/detail.aspx?id=40542071 | journal_article | 受限 | 403  | case:rexa-s03-xiajiagang-thermal-relay-2011 |
| 566 | https://yjglj.tongliao.gov.cn/xwzx/tzgg/202309/t20230918_762863.html?slb=true | official_public | 2xx | 200  | case:tongliao-pump-station-2020 |
| 567 | https://yjglj.wulanchabu.gov.cn/yjdctj/1704645.html | official_public | 2xx | 200  | case:baoyuan-7-27-belt-rollback-2024 |
| 568 | https://zcpt.citicenvirotech.com/cms/webfile/ebi_bulletin/2026-11-16/109584.html | official_public | 2xx | 200  | case:zxhn-bk5006-2026 |
| 569 | https://zenodo.org/records/4294451/files/NUCET_article_60461.pdf?download=1 | journal_article | 网络异常 | — HEAD dns: [Errno 11004] getaddrinfo failed | case:novovoronezh-npp-cooling-tower-deposits-2020 |
| 570 | https://zh-cn.manuals.plus/teio/zdy-type-light-belt-filter-press-manual | third_party_copy | 受限 | 403  | manual:belt-filter-teio-zdy |
| 571 | https://zturbo.com/products/blower/ | third_party_copy | 网络异常 | — HEAD tls: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: certificate has expired (_ssl.c:1032) | manual:centrifugal-blower-zturbo-b |
| 572 | https://zwc.xauat.edu.cn/__local/F/15/90/CE2868915EE4D6A4000ECA0C0B0_B7986DCB_2D5CC.pdf | official_public | 2xx | 200  | case:xauat-grb125-2024 |
