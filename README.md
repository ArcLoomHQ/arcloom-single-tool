# arcloom-single-tool

在 `Profile` 中传入 `loop=SingleToolLoop()`。最多允许一次工具动作。模型要求继续查询或答复被拒绝时返回 `failed`。

## 安装和验证

Python 3.9+。在当前仓库根目录运行。下列命令假设依赖仓库已按原名检出到同级目录。

```shell
python -m pip install ../arcloom .
python -m unittest discover -s tests -v
```

[ArcLoom 核心](https://github.com/LittleBlacky/arcloom)
