# C-SPAN 影片使用许可申请件（RC3）

状态：**已备妥，未提交**（提交需要申请主体的真实姓名/机构邮箱/付费信息，须由用户本人完成或授权代填）。
政策依据：C-SPAN "Copyright & Licensing" 页（https://www.c-span.org/about/copyrightsAndLicensing/ ，正文经 2026-01-01 存档快照逐字读取）。

## 一、政策原文要点（逐字摘录）

1. 「Under C-SPAN's copyright policy a license is generally not required to post a recording of C-SPAN's audio or video coverage of federal government events online for non-commercial purposes so long as C-SPAN is attributed as the source.」
2. 「C-SPAN does NOT permit unlicensed commercial use of any of its audio or video programming (including coverage of federal government events) whether or not C-SPAN is attributed as the source.」许可必需情形列举中含「Documentaries, films, television programs or podcasts」。
3. 非个人主体在公共网站发布联邦事件：**每节目每年 100 美元、单一 URL、仅限流媒体、不允许下载**。
4. 纪录片/影片/其他用途：须经在线表单申请（Atlassian Service Desk，`cspanorg.atlassian.net/servicedesk/customer/portal/1/create/12`），电话 765-497-8282。
5. 非商业转载的充分署名方式：「Keeping a C-SPAN logo on the screen during the non-commercial use constitutes sufficient attribution under this policy.」

## 二、对本项目的直接结论

- 本项目成片属**影片/纪录片**类别 → **C-SPAN 版（AV-01）必须取得书面许可**，不存在"非商业即可用"的豁免。
- **Commons 版（AV-02）不是 C-SPAN 版**：其来源字段为参院银行委员会听证页（SenateGov），许可模板为 `{{PD-USGov-Congress}}`，即国会作品之公有领域副本。**该副本不受 C-SPAN 政策约束**，可作影片素材，但仍须自行承担肖像/名誉/剪辑语境责任。
- 因此策略：**用 AV-02 作画面母版，C-SPAN 许可仅作为"若必须使用 C-SPAN 特有镜头（导播切换、图形、角标）时的备选"**。若最终只用 AV-02，则许可申请可暂不提交。

## 三、待提交的申请正文（可直接粘贴）

主题：License request — documentary use of Senate Banking Committee hearing footage (Dec 3, 2026)

正文：
> I am requesting a license to use C-SPAN video coverage of the Senate Committee on Banking, Housing, and Urban Affairs hearing "Protecting America's AI Advantage: Oversight of U.S. Export Controls" (December 3, 2026), C-SPAN program page: https://www.c-span.org/program/senate-committee/reinstated-nvidia-ceo-jensen-huang-publicly-testifies-over-spy-scandal/688593
>
> Intended use: a short non-commercial documentary/essay film (research and educational screening; no advertising, no monetization). Excerpt length sought: under 3 minutes total, drawn from the public hearing only. Distribution: film-festival submission and personal archive; no broadcast, no paid streaming.
>
> Requested terms: please confirm the applicable fee, the attribution wording you require, and whether the C-SPAN logo must remain visible in the excerpt. If a per-program annual license (USD 100) applies instead, please confirm.

需用户补齐：申请人姓名、联系邮箱、主体性质（个人/机构）、是否接受可能产生的费用。

## 四、替代路径（无需付费）

1. 仅用 AV-02（PD-USGov-Congress）作母版 — 推荐。
2. 用参院银行委员会官方网页转录（S-14..S-17）作字幕文本，画面用 AV-02 对应段落 — 已具备。
3. 若 AV-02 缺失某段，改用 Warner 办公室 Clip1–4（办公室声明广播授权）— 本轮已下载核验。

## 五、合规红线

- 不得把 C-SPAN 版与 Commons 版画面混剪后声称"同一版本"。
- 不得移除 C-SPAN 角标后使用其画面（即便已获非商业转载豁免，也仅限原样转载，不适用于影片）。
- 未取得许可前，AV-01 在 HEARING-AV-STATUS 中维持 `RIGHTS_PENDING`，禁止进入任何对外版本。
