# pairwise-miniapp-subpackage

## 领域

应用开发

## 主题

小程序分包与首屏

## 说明

分包按依赖预载、页面按实例、参数按路由。

## 目录

- `web/__init__.py`
- `web/subpkg.py`：15 个待实现函数，当前全部抛出 `NotImplementedError`
- `tests/test_subpkg.py`：15 个参数化用例
- `conftest.py`：把仓库根目录加入 `sys.path`

## 运行

```bash
python -m pytest -q
```

初始状态：15 个用例全部失败。
