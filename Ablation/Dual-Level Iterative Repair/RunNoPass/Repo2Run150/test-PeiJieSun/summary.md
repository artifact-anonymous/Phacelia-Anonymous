# 运行结果

候选阶段未完成或存在问题，尚未独立验收。L1 导入检查：未执行；L2 测试收集：未执行；L3 测试执行：未执行。阻塞阶段：系统与项目依赖安装。执行原因：Looking in links: /opt/env-agent-wheels, /opt/env-agent-profiles/067d6922c439d543/wheels。未进入第二阶段：Execution stopped at a controller, integrity or scope boundary.

- 状态：`provisioning_failed`
- 环境：`unknown`
- 测试：`not_run`
- 独立验收通过：`false`

| 层级 | 状态 | 计数 |
|---|---|---|
| L1 导入检查 | 未执行 (not_run) | — |
| L2 测试收集 | 未执行 (not_run) | — |
| L3 测试执行 | 未执行 (not_run) | — |

## 分层原因

L1 导入检查：

```text
Looking in links: /opt/env-agent-wheels, /opt/env-agent-profiles/067d6922c439d543/wheels
Requirement already satisfied: Cython<3 in /opt/venv/lib/python3.9/site-packages (0.29.21)
/opt/venv/lib/python3.9/site-packages/Cython/Compiler/Main.py:369: FutureWarning: Cython directive 'language_level' not set, using 2 for now (Py2). This will change in a later release! File: /workspace/recbole/util/cython/random_choice.pyx
  tree = Parsing.p_module(s, pxd, full_module_name)
Compiling recbole/util/cython/random_choice.pyx because it changed.
[1/1] Cythonizing recbole/util/cython/random_choice.pyx
running build_ext
building 'recbole.util.cython.random_choice' extension
creating build/temp.linux-x86_64-cpython-39/recbole/util/cython
g++ -Wno-unused-result -Wsign-compare -DNDEBUG -g -fwrapv -O3 -Wall -fPIC -I/opt/venv/lib/python3.9/site-packages/numpy/core/include -I/opt/venv/include -I/usr/local/include/python3.9 -c recbole/util/cython/random_choice.cpp -o build/temp.linux-x86_64-cpython-39/recbole/util/cython/random_choice.o -std=c++11
creating build/lib.linux-x86_64-cpython-39/recbole/util/cython
g++ -Wno-unused-result -Wsign-compare -DNDEBUG -g -fwrapv -O3 -Wall -shared build/temp.linux-x86_64-cpython-39/recbole/util/cython/random_choice.o -L/usr/local/lib -o build/lib.linux-x86_64-cpython-39/recbole/util/cython/random_choice.cpython-39-x86_64-linux-gnu.so
copying build/lib.linux-x86_64-cpython-39/recbole/util/cython/random_choice.cpython-39-x86_64-linux-gnu.so -> recbole/util/cython

Source integrity check failed; see retained integrity evidence.
```

L2 测试收集：

```text
Looking in links: /opt/env-agent-wheels, /opt/env-agent-profiles/067d6922c439d543/wheels
Requirement already satisfied: Cython<3 in /opt/venv/lib/python3.9/site-packages (0.29.21)
/opt/venv/lib/python3.9/site-packages/Cython/Compiler/Main.py:369: FutureWarning: Cython directive 'language_level' not set, using 2 for now (Py2). This will change in a later release! File: /workspace/recbole/util/cython/random_choice.pyx
  tree = Parsing.p_module(s, pxd, full_module_name)
Compiling recbole/util/cython/random_choice.pyx because it changed.
[1/1] Cythonizing recbole/util/cython/random_choice.pyx
running build_ext
building 'recbole.util.cython.random_choice' extension
creating build/temp.linux-x86_64-cpython-39/recbole/util/cython
g++ -Wno-unused-result -Wsign-compare -DNDEBUG -g -fwrapv -O3 -Wall -fPIC -I/opt/venv/lib/python3.9/site-packages/numpy/core/include -I/opt/venv/include -I/usr/local/include/python3.9 -c recbole/util/cython/random_choice.cpp -o build/temp.linux-x86_64-cpython-39/recbole/util/cython/random_choice.o -std=c++11
creating build/lib.linux-x86_64-cpython-39/recbole/util/cython
g++ -Wno-unused-result -Wsign-compare -DNDEBUG -g -fwrapv -O3 -Wall -shared build/temp.linux-x86_64-cpython-39/recbole/util/cython/random_choice.o -L/usr/local/lib -o build/lib.linux-x86_64-cpython-39/recbole/util/cython/random_choice.cpython-39-x86_64-linux-gnu.so
copying build/lib.linux-x86_64-cpython-39/recbole/util/cython/random_choice.cpython-39-x86_64-linux-gnu.so -> recbole/util/cython

Source integrity check failed; see retained integrity evidence.
```

L3 测试执行：

```text
Looking in links: /opt/env-agent-wheels, /opt/env-agent-profiles/067d6922c439d543/wheels
Requirement already satisfied: Cython<3 in /opt/venv/lib/python3.9/site-packages (0.29.21)
/opt/venv/lib/python3.9/site-packages/Cython/Compiler/Main.py:369: FutureWarning: Cython directive 'language_level' not set, using 2 for now (Py2). This will change in a later release! File: /workspace/recbole/util/cython/random_choice.pyx
  tree = Parsing.p_module(s, pxd, full_module_name)
Compiling recbole/util/cython/random_choice.pyx because it changed.
[1/1] Cythonizing recbole/util/cython/random_choice.pyx
running build_ext
building 'recbole.util.cython.random_choice' extension
creating build/temp.linux-x86_64-cpython-39/recbole/util/cython
g++ -Wno-unused-result -Wsign-compare -DNDEBUG -g -fwrapv -O3 -Wall -fPIC -I/opt/venv/lib/python3.9/site-packages/numpy/core/include -I/opt/venv/include -I/usr/local/include/python3.9 -c recbole/util/cython/random_choice.cpp -o build/temp.linux-x86_64-cpython-39/recbole/util/cython/random_choice.o -std=c++11
creating build/lib.linux-x86_64-cpython-39/recbole/util/cython
g++ -Wno-unused-result -Wsign-compare -DNDEBUG -g -fwrapv -O3 -Wall -shared build/temp.linux-x86_64-cpython-39/recbole/util/cython/random_choice.o -L/usr/local/lib -o build/lib.linux-x86_64-cpython-39/recbole/util/cython/random_choice.cpython-39-x86_64-linux-gnu.so
copying build/lib.linux-x86_64-cpython-39/recbole/util/cython/random_choice.cpython-39-x86_64-linux-gnu.so -> recbole/util/cython

Source integrity check failed; see retained integrity evidence.
```


评测阶段：`candidate`

- Looking in links: /opt/env-agent-wheels, /opt/env-agent-profiles/067d6922c439d543/wheels
Requirement already satisfied: Cython<3 in /opt/venv/lib/python3.9/site-packages (0.29.21)
/opt/venv/lib/python3.9/site-packages/Cython/Compiler/Main.py:369: FutureWarning: Cython directive 'language_level' not set, using 2 for now (Py2). This will change in a later release! File: /workspace/recbole/util/cython/random_choice.pyx
  tree = Parsing.p_module(s, pxd, full_module_name)
Compiling recbole/util/cython/random_choice.pyx because it changed.
[1/1] Cythonizing recbole/util/cython/random_choice.pyx
running build_ext
building 'recbole.util.cython.random_choice' extension
creating build/temp.linux-x86_64-cpython-39/recbole/util/cython
g++ -Wno-unused-result -Wsign-compare -DNDEBUG -g -fwrapv -O3 -Wall -fPIC -I/opt/venv/lib/python3.9/site-packages/numpy/core/include -I/opt/venv/include -I/usr/local/include/python3.9 -c recbole/util/cython/random_choice.cpp -o build/temp.linux-x86_64-cpython-39/recbole/util/cython/random_choice.o -std=c++11
creating build/lib.linux-x86_64-cpython-39/recbole/util/cython
g++ -Wno-unused-result -Wsign-compare -DNDEBUG -g -fwrapv -O3 -Wall -shared build/temp.linux-x86_64-cpython-39/recbole/util/cython/random_choice.o -L/usr/local/lib -o build/lib.linux-x86_64-cpython-39/recbole/util/cython/random_choice.cpython-39-x86_64-linux-gnu.so
copying build/lib.linux-x86_64-cpython-39/recbole/util/cython/random_choice.cpython-39-x86_64-linux-gnu.so -> recbole/util/cython

Source integrity check failed; see retained integrity evidence.

仓库 CI 含外部服务线索；请核对 plan.json 中 test.services 是否覆盖本次测试所需服务。

目标平台：`linux/amd64`；来源：`default_amd64`；No explicit target architecture requirement; default=linux/amd64; host architecture=arm64.

停止原因：Execution stopped at a controller, integrity or scope boundary.

双层修复消融已开启。已用 4/10 轮，其中 0 次回复未通过检查。本次构建执行了 4 个修复方案。
每轮只请求一次修复回复。无效回复和未改变当前配置的回复都占用轮数，冻结复验沿用剩余额度。
构建和冻结复验不会因执行失败自动重跑。模型可以重新提交与当前配置不同的历史方案。

Review the last execution and the repair replies in report.json.

逐层错误、计数与日志路径见 report.json 的 evaluation.layers；完整探针数据（若已执行）见 logs/validation.json。

候选检查通过后，仍需从生成的 Dockerfile 独立重建验收。
