# 运行结果

候选阶段未完成或存在问题，尚未独立验收。L1 导入检查：通过；L2 测试收集：通过；L3 测试执行：失败。执行原因：AttributeError: 'NoneType' object has no attribute 'mesh'。未进入第二阶段：Vanilla repair budget exhausted after 10 replies.

- 状态：`candidate_inconclusive`
- 环境：`unknown`
- 测试：`failed`
- 独立验收通过：`false`

| 层级 | 状态 | 计数 |
|---|---|---|
| L1 导入检查 | 通过 (passed) | scanned_files=47, explicit_total=0, explicit_passed=0 |
| L2 测试收集 | 通过 (passed) | collected=72, passed=0, failed=0, errors=0, skipped=0, xfailed=0, xpassed=0 |
| L3 测试执行 | 失败 (failed) | collected=72, passed=18, failed=36, errors=15, skipped=0, xfailed=3, xpassed=0 |

## 分层原因

L3 测试执行：

```text
AttributeError: 'NoneType' object has no attribute 'mesh'
    It coordinates what should be render and how should it look like.
    
        :param root: bool. If true the brain root mesh is added
        :param atlas_name: str, name of the brainglobe atlas to be used
        :param inset: bool. If true an inset is shown with the brain's outline
        :param title: str. If true a title is added to the top of the window
        :param screenshots_folder: str, Path. Where the screenshots will be saved
        """
        logger.debug(
            f"Creating scene with parameters: root: {root}, atlas_name: '{atlas_name}'', inset: {inset}, screenshots_folder: {screenshots_folder}"
        )
        JupyterMixIn.__init__(self)
    
        self.actors = []  # stores all actors in the scene
        self.labels = []  # stores all `labels` actors in scene
    
        self.atlas = Atlas(atlas_name=atlas_name)
    
        self.screenshots_folder = (
            Path(screenshots_folder)
            if screenshots_folder is not None
            else Path().cwd()
        )
        self.screenshots_folder.mkdir(exist_ok=True)
    
        # Initialise render class
        Render.__init__(self, plotter)
    
        # Get root mesh
        self.root = self.add_brain_region(
            "root",
            alpha=settings.ROOT_ALPHA,
            color=settings.ROOT_COLOR,
            silhouette=bool(root and settings.SHADER_STYLE == "cartoon"),
        )
        self.atlas.root = self.root  # give atlas access to root
>       self._root_mesh = self.root.mesh.clone()
                          ^^^^^^^^^^^^^^
E       AttributeError: 'NoneType' object has no attribute 'mesh'

brainrender/scene.py:77: AttributeError
The region root is in the onthology but does not have a corresponding volume in the atlas being used: allen_mouse_100um. Skipping

```


评测阶段：`candidate`

- Failures require further diagnosis; they do not establish that the environment is ready.

仓库 CI 含外部服务线索；请核对 plan.json 中 test.services 是否覆盖本次测试所需服务。

目标平台：`linux/amd64`；来源：`github_actions`；.github/workflows/test_and_deploy.yml:test runs-on='ubuntu-latest'

停止原因：Vanilla repair budget exhausted after 10 replies.

双层修复消融已开启。已用 10/10 轮，其中 4 次回复未通过检查。本次构建执行了 6 个修复方案。
每轮只请求一次修复回复。无效回复和未改变当前配置的回复都占用轮数，冻结复验沿用剩余额度。
构建和冻结复验不会因执行失败自动重跑。模型可以重新提交与当前配置不同的历史方案。

Review the last execution and the repair replies in report.json.

逐层错误、计数与日志路径见 report.json 的 evaluation.layers；完整探针数据（若已执行）见 logs/validation.json。

候选检查通过后，仍需从生成的 Dockerfile 独立重建验收。
