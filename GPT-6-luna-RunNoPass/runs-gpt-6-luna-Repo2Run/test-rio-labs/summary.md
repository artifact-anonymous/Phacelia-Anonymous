# 运行结果

候选阶段未完成或存在问题，尚未独立验收。L1 导入检查：通过；L2 测试收集：通过；L3 测试执行：失败。以上层级状态属于最终选中候选；最近执行的是另一候选：L1 导入检查：passed；L2 测试收集：passed；L3 测试执行：failed（collected=2719, passed=1926, failed=358, errors=47, skipped=382）。阻塞阶段：运行停止。执行原因：模型修复请求失败；候选尚未完成验收，已保留实际执行结果。未进入第二阶段：候选验证尚未通过。自动修复受阻：模型接口请求失败。

- 状态：`error`
- 环境：`unknown`
- 测试：`failed`
- 独立验收通过：`false`

| 层级 | 状态 | 计数 |
|---|---|---|
| L1 导入检查 | 通过 (passed) | scanned_files=154, explicit_total=0, explicit_passed=0 |
| L2 测试收集 | 通过 (passed) | collected=2719, passed=0, failed=0, errors=0, skipped=0, xfailed=0, xpassed=0 |
| L3 测试执行 | 失败 (failed) | collected=2719, passed=1926, failed=358, errors=47, skipped=382, xfailed=6, xpassed=0 |

## 最近一次候选执行

此结果属于最近执行的候选，不代表最终选中候选或独立验收通过。

| 层级 | 状态 | 计数 |
|---|---|---|
| L1 导入检查 | passed | — |
| L2 测试收集 | passed | collected=2719, passed=0, failed=0, errors=0, skipped=0 |
| L3 测试执行 | failed | collected=2719, passed=1926, failed=358, errors=47, skipped=382 |

## 分层原因

L3 测试执行：

```text
Observed exception sites (100/100 failure records): /workspace/tests/test_documentation.py:47 × 57, /workspace/tests/test_documentation.py:37 × 7, /workspace/tests/test_documentation.py:135 × 6, /workspace/tests/test_docstring_code_blocks.py:148 × 5
AssertionError: ['Import block is un-sorted or un-formatted']
tests/test_docstring_code_blocks.py:148: in test_analyze_code_block
    assert not errors, errors
E   AssertionError: ['Import block is un-sorted or un-formatted']
E   assert not ['Import block is un-sorted or un-formatted']
```


评测阶段：`candidate`

- Failures require further diagnosis; they do not establish that the environment is ready.

仓库 CI 含外部服务线索；请核对 plan.json 中 test.services 是否覆盖本次测试所需服务。

目标平台：`linux/amd64`；来源：`default_amd64`；No explicit target architecture requirement; default=linux/amd64; host architecture=arm64.

错误：

```text
PlannerRequestError: HTTP 400: {
  "error": {
    "message": "Input tokens exceed the configured limit of 922000 tokens. Your messages resulted in 947771 tokens. Please reduce the length of the messages.",
    "type": "invalid_request_error",
    "param": "messages",
    "code": "context_length_exceeded"
  }
}
```

停止原因：模型修复请求失败；候选尚未完成验收，已保留实际执行结果。

诊断观察（引文已核验；不替代测试结果，不证明失败因果或不可修复）：

- 候选 `0a10aa45b49d` / `other_observation`：Collection failed when the project accessed `imy.docstrings.ClassField`.

第 4 次执行的逐项诊断（原始测试结果保留）

- `tests/test_docstring_code_blocks.py::test_code_block_is_formatted[ProgressBar]` (call) 需要进一步取证
- `tests/test_docstring_code_blocks.py::test_analyze_code_block[Banner]` (call) 需要进一步取证
- `tests/test_documentation.py::Test_build_css_source::test_param_description[sess]` (call) 需要进一步取证
- `tests/test_docstring_code_blocks.py::test_analyze_code_block[Calendar]` (call) 需要进一步取证
- `tests/test_documentation.py::Test_build_javascript_source::test_param_description[sess]` (call) 需要进一步取证
- `tests/test_documentation.py::Test_build_javascript_source::test_summary` (call) 需要进一步取证
- `tests/test_documentation.py::Test_initialize::test_param_description[cls]` (call) 需要进一步取证
- `tests/test_documentation.py::Test_initialize::test_details` (call) 需要进一步取证
- `tests/test_documentation.py::Test_initialize::test_summary` (call) 需要进一步取证
- `tests/test_documentation.py::TestDevelComponent::test_method_parameter_descriptions[build_css_source]` (call) 需要进一步取证
- `tests/test_documentation.py::TestDialogContainer::test_details` (call) 需要进一步取证
- `tests/test_documentation.py::TestDevelComponent::test_method_parameter_descriptions[initialize]` (call) 需要进一步取证
- `tests/test_documentation.py::TestDevelComponent::test_method_parameter_descriptions[__init__]` (call) 需要进一步取证
- `tests/test_docstring_code_blocks.py::test_analyze_code_block[CustomListItem]` (call) 需要进一步取证
- `tests/test_documentation.py::TestDialogContainer::test_summary` (call) 需要进一步取证
- `tests/test_documentation.py::TestDevelComponent::test_method_details[build_css_source]` (call) 需要进一步取证
- `tests/test_documentation.py::TestDevelComponent::test_method_details[build_javascript_source]` (call) 需要进一步取证
- `tests/test_documentation.py::TestDevelComponent::test_method_details[initialize]` (call) 需要进一步取证
- `tests/test_documentation.py::TestDevelComponent::test_method_summary[build_css_source]` (call) 需要进一步取证
- `tests/test_documentation.py::TestDevelComponent::test_method_summary[build_javascript_source]` (call) 需要进一步取证
- `tests/test_documentation.py::TestDevelComponent::test_method_summary[initialize]` (call) 需要进一步取证
- `tests/test_documentation.py::TestDevelComponent::test_details` (call) 需要进一步取证
- `tests/test_documentation.py::TestDefaultRootComponent::test_details` (call) 需要进一步取证
- `tests/test_documentation.py::TestDefaultRootComponent::test_summary` (call) 需要进一步取证
- `tests/test_documentation.py::TestDateInput::test_method_parameter_descriptions[__init__]` (call) 需要进一步取证
- `tests/test_documentation.py::Test_force_refresh::test_param_description[self]` (call) 需要进一步取证
- `tests/test_documentation.py::Test_call_event_handler::test_param_description[self]` (call) 需要进一步取证
- `tests/test_documentation.py::Test_build::test_param_description[self]` (call) 需要进一步取证
- `tests/test_documentation.py::Test_bind::test_param_description[self]` (call) 需要进一步取证
- `tests/test_documentation.py::Test_bind::test_details` (call) 需要进一步取证
- `tests/test_documentation.py::Test_bind::test_summary` (call) 需要进一步取证
- `tests/test_documentation.py::TestComponent::test_method_details[bind]` (call) 需要进一步取证
- `tests/test_documentation.py::TestComponent::test_method_summary[bind]` (call) 需要进一步取证
- `tests/test_documentation.py::TestCodeExplorer::test_method_parameter_descriptions[__init__]` (call) 需要进一步取证
- `tests/test_documentation.py::TestCodeExplorer::test_details` (call) 需要进一步取证
- `tests/test_documentation.py::TestCodeExplorer::test_summary` (call) 需要进一步取证
- `tests/test_documentation.py::Test_session::test_param_description[self]` (call) 需要进一步取证
- `tests/test_documentation.py::Test_session::test_details` (call) 需要进一步取证
- `tests/test_documentation.py::TestAutoForm::test_method_parameter_descriptions[__init__]` (call) 需要进一步取证
- `tests/test_documentation.py::TestAutoForm::test_details` (call) 需要进一步取证
- `tests/test_documentation.py::Test_blend::test_param_description[self]` (call) 需要进一步取证
- `tests/test_documentation.py::Test_desaturated::test_param_description[self]` (call) 需要进一步取证
- `tests/test_documentation.py::Test_darker::test_param_description[self]` (call) 需要进一步取证
- `tests/test_documentation.py::Test_brighter::test_param_description[self]` (call) 需要进一步取证
- `tests/test_documentation.py::Test_replace::test_param_description[all_caps]` (call) 需要进一步取证
- `tests/test_documentation.py::Test_replace::test_param_description[strikethrough]` (call) 需要进一步取证
- `tests/test_documentation.py::Test_replace::test_param_description[underlined]` (call) 需要进一步取证
- `tests/test_documentation.py::Test_replace::test_param_description[font_weight]` (call) 需要进一步取证
- `tests/test_documentation.py::Test_replace::test_param_description[italic]` (call) 需要进一步取证
- `tests/test_documentation.py::Test_replace::test_param_description[font_size]` (call) 需要进一步取证
- `tests/test_documentation.py::Test_replace::test_param_description[fill]` (call) 需要进一步取证
- `tests/test_documentation.py::Test_replace::test_param_description[font]` (call) 需要进一步取证
- `tests/test_documentation.py::Test_replace::test_param_description[self]` (call) 需要进一步取证
- `tests/test_documentation.py::Test_replace::test_details` (call) 需要进一步取证
- `tests/test_documentation.py::Test_replace::test_summary` (call) 需要进一步取证
- `tests/test_documentation.py::Test_from_gray::test_param_description[cls]` (call) 需要进一步取证
- `tests/test_documentation.py::Test_from_grey::test_param_description[cls]` (call) 需要进一步取证
- `tests/test_documentation.py::Test_from_hsv::test_param_description[cls]` (call) 需要进一步取证
- `tests/test_docstring_code_blocks.py::test_analyze_code_block[add0]` (call) 需要进一步取证
- `tests/test_documentation.py::Test_from_hex::test_param_description[cls]` (call) 需要进一步取证
- `tests/test_documentation.py::TestDialogContainer::test_method_summary[serialize]` (call) 需要进一步取证
- `tests/test_documentation.py::Test_build_css_source::test_details` (call) 需要进一步取证
- `tests/test_documentation.py::Test_build_javascript_source::test_details` (call) 需要进一步取证
- `tests/test_documentation.py::Test_initialize::test_param_description[directory_path]` (call) 需要进一步取证
- `tests/test_docstring_code_blocks.py::test_analyze_code_block[as_fastapi]` (call) 需要进一步取证
- `tests/test_documentation.py::Test_from_rgb::test_param_description[cls]` (call) 需要进一步取证
- `tests/test_documentation.py::Test_from_oklab::test_param_description[cls]` (call) 需要进一步取证
- `tests/test_documentation.py::Test_as_plotly::test_param_description[self]` (call) 需要进一步取证
- `tests/test_documentation.py::Test_build_css_source::test_summary` (call) 需要进一步取证
- `tests/test_documentation.py::Test_hexa::test_param_description[self]` (call) 需要进一步取证
- `tests/test_documentation.py::Test_hex::test_param_description[self]` (call) 需要进一步取证
- `tests/test_documentation.py::Test_perceived_brightness::test_param_description[self]` (call) 需要进一步取证
- `tests/test_documentation.py::Test_value::test_param_description[self]` (call) 需要进一步取证
- `tests/test_documentation.py::TestDialogContainer::test_method_details[serialize]` (call) 需要进一步取证
- `tests/test_documentation.py::Test_build_css_source::test_param_description[cls]` (call) 需要进一步取证
- `tests/test_documentation.py::Test_build_javascript_source::test_param_description[cls]` (call) 需要进一步取证
- `tests/test_documentation.py::Test_saturation::test_param_description[self]` (call) 需要进一步取证
- `tests/test_documentation.py::Test_hue::test_param_description[self]` (call) 需要进一步取证
- `tests/test_documentation.py::Test___init__::test_details` (call) 需要进一步取证
- `tests/test_documentation.py::Test___init__::test_param_description[self]` (call) 需要进一步取证
- `tests/test_documentation.py::Test___init__::test_param_description[background]` (call) 需要进一步取证
- `tests/test_documentation.py::Test___init__::test_param_description[background_variant]` (call) 需要进一步取证
- `tests/test_documentation.py::Test___init__::test_param_description[background_active]` (call) 需要进一步取证
- `tests/test_documentation.py::Test___init__::test_param_description[foreground]` (call) 需要进一步取证
- `tests/test_documentation.py::Test_as_fastapi::test_param_description[self]` (call) 需要进一步取证
- `tests/test_documentation.py::Test_run_as_web_server::test_param_description[self]` (call) 需要进一步取证
- `tests/test_documentation.py::Test_run_in_browser::test_param_description[self]` (call) 需要进一步取证
- `tests/test_documentation.py::Test_run_in_window::test_param_description[self]` (call) 需要进一步取证
- `tests/test_documentation.py::TestColor::test_attribute_description[GREY]` (call) 需要进一步取证
- `tests/test_documentation.py::Test_oklab::test_param_description[self]` (call) 需要进一步取证
- `tests/test_documentation.py::Test_oklaba::test_param_description[self]` (call) 需要进一步取证
- `tests/test_documentation.py::Test_rgb::test_param_description[self]` (call) 需要进一步取证
- `tests/test_documentation.py::Test_rgba::test_param_description[self]` (call) 需要进一步取证
- `tests/test_documentation.py::Test_red::test_param_description[self]` (call) 需要进一步取证
- `tests/test_documentation.py::Test_green::test_param_description[self]` (call) 需要进一步取证
- `tests/test_documentation.py::Test_blue::test_param_description[self]` (call) 需要进一步取证
- `tests/test_documentation.py::Test_opacity::test_param_description[self]` (call) 需要进一步取证
- `tests/test_documentation.py::Test_srgb::test_param_description[self]` (call) 需要进一步取证
- `tests/test_documentation.py::Test_srgba::test_param_description[self]` (call) 需要进一步取证
- `tests/test_documentation.py::Test_hsv::test_param_description[self]` (call) 需要进一步取证

导出候选与最后一次执行不同：上面的验收结论属于导出候选 `301233a5ebeb`；最后执行候选为 `cd7c35b0adb6`。
最后一次执行的失败（不替代导出候选的验收结果）：

```text
AssertionError: ['Import block is un-sorted or un-formatted']
```

LLM 修复活动：局部提案请求 5 次，契约拒绝 4 次，实际执行修复 2 轮，外层重规划请求 2 次、选中新策略 1 次，重复或不可执行提案 0 次，前置步骤解析 0 次，制品搜索 0 次。
自动依赖取证查询 1 次。

修复过程与模型请求记录：`logs/progress.log`；结构化事件：`logs/events.jsonl`。

策略搜索轮次：2/5；实际候选执行：4 次，其中修复后执行 2 次。未通过校验的提案不计为环境执行失败。网络、镜像拉取、Artifact Recovery 与 LLM 协议重试均使用独立小预算；单个小循环不消耗环境计数，只有完整 repair/artifact 前沿耗尽才会升级一次 environment attempt。

供应商返回上下文长度超限；检查实际请求大小及供应商模型容量，不要通过增加网络重试处理。

逐层错误、计数与日志路径见 report.json 的 evaluation.layers；完整探针数据（若已执行）见 logs/validation.json。

候选检查通过后，仍需从生成的 Dockerfile 独立重建验收。
