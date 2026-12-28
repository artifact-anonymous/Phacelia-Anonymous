# 运行结果

独立验收未通过。L1 导入检查：通过；L2 测试收集：通过；L3 测试执行：失败。执行原因：tests/test_nested_transitions.py:95: in test_start。

- 状态：`completed_with_findings`
- 环境：`unknown`
- 测试：`failed`
- 独立验收通过：`false`

| 层级 | 状态 | 计数 |
|---|---|---|
| L1 导入检查 | 通过 (passed) | scanned_files=122, explicit_total=0, explicit_passed=0 |
| L2 测试收集 | 通过 (passed) | collected=56, passed=0, failed=0, errors=0, skipped=0, xfailed=0, xpassed=0 |
| L3 测试执行 | 失败 (failed) | collected=56, passed=55, failed=1, errors=0, skipped=0, xfailed=0, xpassed=0 |

## 分层原因

L3 测试执行：

```text
tests/test_nested_transitions.py:95: in test_start

    result = await handler(event, data)
             ^^^^^^^^^^^^^^^^^^^^^^^^^^
/opt/venv/lib/python3.12/site-packages/aiogram/dispatcher/event/handler.py:43: in call
    return await wrapped()
           ^^^^^^^^^^^^^^^
src/aiogram_dialog/dialog.py:145: in _callback_handler
    await window.process_callback(cleaned_callback, self, dialog_manager)
src/aiogram_dialog/window.py:104: in process_callback
    await self.keyboard.process_callback(callback, dialog, manager)
src/aiogram_dialog/widgets/kbd/base.py:68: in process_callback
    return await self._process_own_callback(
src/aiogram_dialog/widgets/kbd/button.py:36: in _process_own_callback
    await self.on_click.process_event(callback, self, manager)
src/aiogram_dialog/widgets/widget_event.py:34: in process_event
    await self.callback(event, source, manager, *args, **kwargs)
src/aiogram_dialog/widgets/kbd/state.py:143: in _on_click
    await manager.done(self.result, show_mode=self.show_mode)
src/aiogram_dialog/manager/manager.py:167: in done
    await dialog.process_result(old_context.start_data, result, self)
src/aiogram_dialog/dialog.py:175: in process_result
    await self._process_callback(
src/aiogram_dialog/dialog.py:100: in _process_callback
    await callback(*args, **kwargs)
tests/test_nested_transitions.py:41: in on_process_result_sub
    await dialog_manager.done()
src/aiogram_dialog/manager/manager.py:158: in done
    await self.mark_closed()
src/aiogram_dialog/manager/manager.py:191: in mark_closed
    self._data[CONTEXT_KEY] = await storage.load_context(intent_id)
                              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
src/aiogram_dialog/context/storage.py:34: in load_context
    raise UnknownIntent(
E   aiogram_dialog.api.exceptions.UnknownIntent: Context not found for intent id: Ahiul5
```


评测阶段：`independent_replay`

- Failures require further diagnosis; they do not establish that the environment is ready.

双层修复消融已开启。已用 1/10 轮，其中 0 次回复未通过检查。本次构建执行了 1 个修复方案。
每轮只请求一次修复回复。无效和重复方案占用轮数，冻结复验沿用剩余额度。

逐层错误、计数与日志路径见 report.json 的 evaluation.layers；完整探针数据（若已执行）见 evaluation/logs/validation.json。
