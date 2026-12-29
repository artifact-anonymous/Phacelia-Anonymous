# 运行结果

候选阶段未完成或存在问题，尚未独立验收。L1 导入检查：通过；L2 测试收集：通过；L3 测试执行：失败。执行原因：Observed exception sites (27/27 failure records): /opt/venv/lib/python3.7/site-packages/dash/testing/browser.py:286 × 22, /opt/venv/lib/python3.7/site-packages/selenium/webdriver/remote/errorhandler.py:242 × 5。未进入第二阶段：Vanilla repair budget exhausted after 10 replies.

- 状态：`candidate_inconclusive`
- 环境：`unknown`
- 测试：`failed`
- 独立验收通过：`false`

| 层级 | 状态 | 计数 |
|---|---|---|
| L1 导入检查 | 通过 (passed) | scanned_files=54, explicit_total=0, explicit_passed=0 |
| L2 测试收集 | 通过 (passed) | collected=135, passed=0, failed=0, errors=0, skipped=1, xfailed=0, xpassed=0 |
| L3 测试执行 | 失败 (failed) | collected=128, passed=101, failed=27, errors=0, skipped=1, xfailed=0, xpassed=0 |

## 分层原因

L1 导入检查：

```text
Runtime-confirmed import sites: six.moves.urllib.request
已实际导入（已观测位置）：six.moves.urllib.request
```

L3 测试执行：

```text
Observed exception sites (27/27 failure records): /opt/venv/lib/python3.7/site-packages/dash/testing/browser.py:286 × 22, /opt/venv/lib/python3.7/site-packages/selenium/webdriver/remote/errorhandler.py:242 × 5
selenium.common.exceptions.ElementClickInterceptedException: Message: element click intercepted: Element <button id="submit-prop-button">...</button> is not clickable at point (39, 39). Other element would receive the click: <canvas width="1050" height="883" style="position: absolute; top: 0px; left: 0px;"></canvas>
.14.0.min.js HTTP/1.1" 200 -
INFO     werkzeug:_internal.py:224 127.0.0.1 - - [28/Dec/2026 10:57:16] "GET /_dash-component-suites/dash/dcc/dash_core_components.v2_9_2m1798454865.js HTTP/1.1" 200 -
INFO     werkzeug:_internal.py:224 127.0.0.1 - - [28/Dec/2026 10:57:16] "GET /_dash-component-suites/dash/dash-renderer/build/dash_renderer.v2_9_3m1798454865.min.js HTTP/1.1" 200 -
INFO     werkzeug:_internal.py:224 127.0.0.1 - - [28/Dec/2026 10:57:16] "GET /_dash-component-suites/dash/deps/react-dom@16.v2_9_3m1798454865.14.0.min.js HTTP/1.1" 200 -
INFO     werkzeug:_internal.py:224 127.0.0.1 - - [28/Dec/2026 10:57:16] "GET /_dash-component-suites/dash/dcc/dash_core_components-shared.v2_9_2m1798454865.js HTTP/1.1" 200 -
INFO     werkzeug:_internal.py:224 127.0.0.1 - - [28/Dec/2026 10:57:16] "GET /_dash-component-suites/dash/dash_table/bundle.v5_2_4m1798454865.js HTTP/1.1" 200 -
INFO     werkzeug:_internal.py:224 127.0.0.1 - - [28/Dec/2026 10:57:16] "GET /_dash-component-suites/dash/html/dash_html_components.v2_0_11m1798454865.min.js HTTP/1.1" 200 -
INFO     werkzeug:_internal.py:224 127.0.0.1 - - [28/Dec/2026 10:57:17] "GET /_dash-layout HTTP/1.1" 200 -
INFO     werkzeug:_internal.py:224 127.0.0.1 - - [28/Dec/2026 10:57:17] "GET /_dash-dependencies HTTP/1.1" 200 -
INFO     werkzeug:_internal.py:224 127.0.0.1 - - [28/Dec/2026 10:57:17] "GET /_favicon.ico?v=2.9.3 HTTP/1.1" 200 -
INFO     werkzeug:_internal.py:224 127.0.0.1 - - [28/Dec/2026 10:57:17] "GET /_dash-component-suites/dash_bio/async-alignment.js HTTP/1.1" 200 -
INFO     werkzeug:_internal.py:224 127.0.0.1 - - [28/Dec/2026 10:57:17] "GET /_dash-component-suites/dash_bio/dash_bio-shared.js HTTP/1.1" 200 -
INFO     werkzeug:_internal.py:224 127.0.0.1 - - [28/Dec/2026 10:57:17] "POST /_dash-update-component HTTP/1.1" 204 -
```


评测阶段：`candidate`

- Failures require further diagnosis; they do not establish that the environment is ready.

资源清理警告：
- checkpoint-cleanup-checkpoint-020b9200a682: Error response from daemon: No such image: repo-env-agent:checkpoint-020b9200a682

- checkpoint-cleanup-checkpoint-034cd6ad34ad: Error response from daemon: No such image: repo-env-agent:checkpoint-034cd6ad34ad

- checkpoint-cleanup-checkpoint-03a510e4b741: Error response from daemon: No such image: repo-env-agent:checkpoint-03a510e4b741

- checkpoint-cleanup-checkpoint-1e29425e52b7: Error response from daemon: No such image: repo-env-agent:checkpoint-1e29425e52b7

- checkpoint-cleanup-checkpoint-1f45c49bd7fc: Error response from daemon: No such image: repo-env-agent:checkpoint-1f45c49bd7fc

- checkpoint-cleanup-checkpoint-1f5c3a88f654: Error response from daemon: No such image: repo-env-agent:checkpoint-1f5c3a88f654

- checkpoint-cleanup-checkpoint-2277e9d21099: Error response from daemon: No such image: repo-env-agent:checkpoint-2277e9d21099

- checkpoint-cleanup-checkpoint-2609f9eaf912: Error response from daemon: No such image: repo-env-agent:checkpoint-2609f9eaf912

- checkpoint-cleanup-checkpoint-261f5162a574: Error response from daemon: No such image: repo-env-agent:checkpoint-261f5162a574

- checkpoint-cleanup-checkpoint-29e90567f26d: Error response from daemon: No such image: repo-env-agent:checkpoint-29e90567f26d

- checkpoint-cleanup-checkpoint-2aad3fbabb23: Error response from daemon: No such image: repo-env-agent:checkpoint-2aad3fbabb23

- checkpoint-cleanup-checkpoint-2fa4ff72b8cc: Error response from daemon: No such image: repo-env-agent:checkpoint-2fa4ff72b8cc

- checkpoint-cleanup-checkpoint-35358fba55ee: Error response from daemon: No such image: repo-env-agent:checkpoint-35358fba55ee

- checkpoint-cleanup-checkpoint-385c5058c827: Error response from daemon: No such image: repo-env-agent:checkpoint-385c5058c827

- checkpoint-cleanup-checkpoint-3bbafa3253db: Error response from daemon: No such image: repo-env-agent:checkpoint-3bbafa3253db

- checkpoint-cleanup-checkpoint-3e15bfd0e3c0: Error response from daemon: No such image: repo-env-agent:checkpoint-3e15bfd0e3c0

- checkpoint-cleanup-checkpoint-46495fc5bcb1: Error response from daemon: No such image: repo-env-agent:checkpoint-46495fc5bcb1

- checkpoint-cleanup-checkpoint-474682cb8966: Error response from daemon: No such image: repo-env-agent:checkpoint-474682cb8966

- checkpoint-cleanup-checkpoint-498f4f6fa8cf: Error response from daemon: No such image: repo-env-agent:checkpoint-498f4f6fa8cf

- checkpoint-cleanup-checkpoint-4ce66d202576: Error response from daemon: No such image: repo-env-agent:checkpoint-4ce66d202576

- checkpoint-cleanup-checkpoint-4e7dfac00bee: Error response from daemon: No such image: repo-env-agent:checkpoint-4e7dfac00bee

- checkpoint-cleanup-checkpoint-51ab75372374: Error response from daemon: No such image: repo-env-agent:checkpoint-51ab75372374

- checkpoint-cleanup-checkpoint-57afbd5879bc: Error response from daemon: No such image: repo-env-agent:checkpoint-57afbd5879bc

- checkpoint-cleanup-checkpoint-5d02345b785b: Error response from daemon: No such image: repo-env-agent:checkpoint-5d02345b785b

- checkpoint-cleanup-checkpoint-5d5e8ed5e0a6: Error response from daemon: No such image: repo-env-agent:checkpoint-5d5e8ed5e0a6

- checkpoint-cleanup-checkpoint-5edd87a59904: Error response from daemon: No such image: repo-env-agent:checkpoint-5edd87a59904

- checkpoint-cleanup-checkpoint-62af3ea72cc2: Error response from daemon: No such image: repo-env-agent:checkpoint-62af3ea72cc2

- checkpoint-cleanup-checkpoint-73cbdc0b3a11: Error response from daemon: No such image: repo-env-agent:checkpoint-73cbdc0b3a11

- checkpoint-cleanup-checkpoint-79804c6c0fcf: Error response from daemon: No such image: repo-env-agent:checkpoint-79804c6c0fcf

- checkpoint-cleanup-checkpoint-7b831f743721: Error response from daemon: No such image: repo-env-agent:checkpoint-7b831f743721

- checkpoint-cleanup-checkpoint-7cd54510448a: Error response from daemon: No such image: repo-env-agent:checkpoint-7cd54510448a

- checkpoint-cleanup-checkpoint-7cfe678762c7: Error response from daemon: No such image: repo-env-agent:checkpoint-7cfe678762c7

- checkpoint-cleanup-checkpoint-7f64ba24a4ad: Error response from daemon: No such image: repo-env-agent:checkpoint-7f64ba24a4ad

- checkpoint-cleanup-checkpoint-8dab3d8c1861: Error response from daemon: No such image: repo-env-agent:checkpoint-8dab3d8c1861

- checkpoint-cleanup-checkpoint-8e0e5a4040fb: Error response from daemon: No such image: repo-env-agent:checkpoint-8e0e5a4040fb

- checkpoint-cleanup-checkpoint-9a3c7e23befb: Error response from daemon: No such image: repo-env-agent:checkpoint-9a3c7e23befb

- checkpoint-cleanup-checkpoint-9d55d7901b75: Error response from daemon: No such image: repo-env-agent:checkpoint-9d55d7901b75

- checkpoint-cleanup-checkpoint-9f74cb26d6ac: Error response from daemon: No such image: repo-env-agent:checkpoint-9f74cb26d6ac

- checkpoint-cleanup-checkpoint-a0e7387a8ac3: Error response from daemon: No such image: repo-env-agent:checkpoint-a0e7387a8ac3

- checkpoint-cleanup-checkpoint-a41e30a305a0: Error response from daemon: No such image: repo-env-agent:checkpoint-a41e30a305a0

- checkpoint-cleanup-checkpoint-b2bbf4adeb73: Error response from daemon: No such image: repo-env-agent:checkpoint-b2bbf4adeb73

- checkpoint-cleanup-checkpoint-ba7d4e7fd8cd: Error response from daemon: No such image: repo-env-agent:checkpoint-ba7d4e7fd8cd

- checkpoint-cleanup-checkpoint-ba9c24bbde08: Error response from daemon: No such image: repo-env-agent:checkpoint-ba9c24bbde08

- checkpoint-cleanup-checkpoint-c49c0ffa7c20: Error response from daemon: No such image: repo-env-agent:checkpoint-c49c0ffa7c20

- checkpoint-cleanup-checkpoint-c4ba236a1859: Error response from daemon: No such image: repo-env-agent:checkpoint-c4ba236a1859

- checkpoint-cleanup-checkpoint-c5c8352e616b: Error response from daemon: No such image: repo-env-agent:checkpoint-c5c8352e616b

- checkpoint-cleanup-checkpoint-c6710faccb4e: Error response from daemon: No such image: repo-env-agent:checkpoint-c6710faccb4e

- checkpoint-cleanup-checkpoint-c8a980899bf4: Error response from daemon: No such image: repo-env-agent:checkpoint-c8a980899bf4

- checkpoint-cleanup-checkpoint-cda02412ba40: Error response from daemon: No such image: repo-env-agent:checkpoint-cda02412ba40

- checkpoint-cleanup-checkpoint-d223011545bc: Error response from daemon: No such image: repo-env-agent:checkpoint-d223011545bc

- checkpoint-cleanup-checkpoint-d3cb19999373: Error response from daemon: No such image: repo-env-agent:checkpoint-d3cb19999373

- checkpoint-cleanup-checkpoint-dd3a5019b6d5: Error response from daemon: No such image: repo-env-agent:checkpoint-dd3a5019b6d5

- checkpoint-cleanup-checkpoint-e11df44e5720: Error response from daemon: No such image: repo-env-agent:checkpoint-e11df44e5720

- checkpoint-cleanup-checkpoint-e4c56549d771: Error response from daemon: No such image: repo-env-agent:checkpoint-e4c56549d771

- checkpoint-cleanup-checkpoint-e4d21f17eaad: Error response from daemon: No such image: repo-env-agent:checkpoint-e4d21f17eaad

- checkpoint-cleanup-checkpoint-e65fde935e94: Error response from daemon: No such image: repo-env-agent:checkpoint-e65fde935e94

- checkpoint-cleanup-checkpoint-e9b3de3627da: Error response from daemon: No such image: repo-env-agent:checkpoint-e9b3de3627da

- checkpoint-cleanup-checkpoint-eab8d1a93afe: Error response from daemon: No such image: repo-env-agent:checkpoint-eab8d1a93afe

- checkpoint-cleanup-checkpoint-edd77b55d51f: Error response from daemon: No such image: repo-env-agent:checkpoint-edd77b55d51f

- checkpoint-cleanup-checkpoint-ef9dde679939: Error response from daemon: No such image: repo-env-agent:checkpoint-ef9dde679939

- checkpoint-cleanup-checkpoint-f11433ff1016: Error response from daemon: No such image: repo-env-agent:checkpoint-f11433ff1016

- checkpoint-cleanup-checkpoint-f79d3a072b1f: Error response from daemon: No such image: repo-env-agent:checkpoint-f79d3a072b1f

- checkpoint-cleanup-checkpoint-f7efc62e72ff: Error response from daemon: No such image: repo-env-agent:checkpoint-f7efc62e72ff

- checkpoint-cleanup-checkpoint-f8ce13b35393: Error response from daemon: No such image: repo-env-agent:checkpoint-f8ce13b35393

- checkpoint-cleanup-checkpoint-fac5ff91146f: Error response from daemon: No such image: repo-env-agent:checkpoint-fac5ff91146f

- checkpoint-cleanup-checkpoint-fb571cb44a12: Error response from daemon: No such image: repo-env-agent:checkpoint-fb571cb44a12

- checkpoint-cleanup-checkpoint-fbcf6ba68957: Error response from daemon: No such image: repo-env-agent:checkpoint-fbcf6ba68957

- image-cleanup-candidate-2394ea131576: Error response from daemon: No such image: repo-env-agent:candidate-2394ea131576

- image-cleanup-candidate-1f25c840ae01: Error response from daemon: No such image: repo-env-agent:candidate-1f25c840ae01

- image-cleanup-candidate-5126cda25698: Error response from daemon: No such image: repo-env-agent:candidate-5126cda25698


仓库 CI 含外部服务线索；请核对 plan.json 中 test.services 是否覆盖本次测试所需服务。

目标平台：`linux/amd64`；来源：`default_amd64`；No explicit target architecture requirement; default=linux/amd64; host architecture=arm64.

停止原因：Vanilla repair budget exhausted after 10 replies.

双层修复消融已开启。已用 10/10 轮，其中 3 次回复未通过检查。本次构建执行了 7 个修复方案。
每轮只请求一次修复回复。无效回复和未改变当前配置的回复都占用轮数，冻结复验沿用剩余额度。
构建和冻结复验不会因执行失败自动重跑。模型可以重新提交与当前配置不同的历史方案。

Review the last execution and the repair replies in report.json.

逐层错误、计数与日志路径见 report.json 的 evaluation.layers；完整探针数据（若已执行）见 logs/validation.json。

候选检查通过后，仍需从生成的 Dockerfile 独立重建验收。
