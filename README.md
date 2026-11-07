# 行测随行公开文档

本仓库只存放行测随行的隐私政策、帮助与支持、用户服务条款及静态网页，不包含APP源码、题库、学习记录或购买凭证。

服务提供者：zhuangwei。客服：zhuangwei。客服及隐私联系邮箱：zw.zhuangwei@gmail.com。

文档更新日期：2026年11月7日。文档上传不代表APP、内购商品、题库审核、备案适用性或App Store发布已经完成。

## 文件与维护

|内容|可编辑正文|生成网页|
|---|---|---|
|隐私政策|[docs/privacy.zh-CN.md](docs/privacy.zh-CN.md)|[privacy/index.html](privacy/index.html)|
|帮助与支持|[docs/support.zh-CN.md](docs/support.zh-CN.md)|[support/index.html](support/index.html)|
|用户服务条款|[docs/terms.zh-CN.md](docs/terms.zh-CN.md)|[terms/index.html](terms/index.html)|

首页为 `index.html`，样式为 `assets/site.css`。没有广告、统计脚本、第三方字体、上传表单或网页购买功能。GitHub Pages仍会为安全目的记录访问者IP，不能宣称网站无日志。

修改 `docs/` 中正文后，在仓库根目录执行 `python3 scripts/build_site.py`，检查生成页面再一并提交。脚本只使用Python标准库，遇到待填占位项会拒绝生成，不自动推送或修改GitHub设置。

## 配置GitHub Pages

上传文件与启用Pages是不同操作。本次文件不包含自动发布工作流，也不自动修改仓库设置。

1. 打开仓库的 **Settings → Pages**。
2. 在 **Build and deployment** 中选择 **Deploy from a branch**。
3. 分支选择 `main`，目录选择 `/(root)`，保存。
4. 等待GitHub完成部署，通过Pages设置中的 **Visit site** 确认真实地址。
5. 测试未登录浏览器、手机和中国大陆实际网络下的访问；确认HTTPS、导航和邮箱链接正常。

默认项目站点部署成功后，预计使用下列地址；这不是已经部署成功的声明。如已有自定义域名或账户级重定向，以GitHub设置实际返回的地址为准。

- 首页：`https://zwxxj.github.io/app_docs/`
- 隐私政策：`https://zwxxj.github.io/app_docs/privacy/`
- 支持：`https://zwxxj.github.io/app_docs/support/`
- 使用条款：`https://zwxxj.github.io/app_docs/terms/`

App Store Connect的Privacy Policy URL填隐私政策页面，Support URL填支持页面；App内的公开链接也应同步。完成实际访问验证后才能作为可用发布网址，不能把GitHub仓库文件地址当作正式网页。

## 发布和运营核对

1. 核对主体名称与实际个人开发者身份及适用的公开联系资料。用户提供的 `zhuangwei` 按原文使用，本仓库不认证其法定身份。
2. 验证客服邮箱实际可收信、可回复，并落实隐私请求和问题处理；本仓库不会代发测试邮件。
3. 根据拟提交的最终二进制复核本地记录、备份、StoreKit和网络行为；功能变化时同步政策及App Store隐私问卷。
4. 文档未将任何商品标记为已获批或可售，也不在网页开展购买。商品实际价格和状态由App Store提供。
5. GitHub Pages存在对在线业务、电商及以商业交易或商业SaaS为主要目的站点的使用限制。仅限说明文档的实际用途仍需符合其条款，不能据此视为GitHub已给予商业豁免。
6. 页面和客服使用GitHub、Google基础设施，不承诺仅在中国境内处理；依法适用的主体公示及个人信息处理要求仍需核对，本文档不代表资质或备案结论。

## 官方参考

- [创建GitHub Pages站点](https://docs.github.com/en/pages/getting-started-with-github-pages/creating-a-github-pages-site)
- [GitHub Pages使用限制](https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits)
- [GitHub Pages访问数据说明](https://docs.github.com/en/pages/getting-started-with-github-pages/what-is-github-pages#data-collection)
- [GitHub隐私声明](https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement)
- [Google隐私政策](https://policies.google.com/privacy?hl=zh-CN)
- [Apple隐私申报](https://developer.apple.com/app-store/app-privacy-details/)
