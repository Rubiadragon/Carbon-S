# 参与联合评估与训练样本设计

[首页](README.zh-CN.md) · [English](CONTRIBUTING.en.md)

欢迎用中文或英文提交 PR。联合训练目前从共同编写样本开始，仓库没有集中收集数据或更新权重的服务。

## 提交一对偏好样本

在 `examples/` 下新增一个 JSON 文件。为同一任务保留一个通过回读的结果和一个看似成功的反例。相同任务键只进入一个数据分区。

```json
{"task_id":"submit-01","input":"ACK only","chosen":"pending","rejected":"completed","split":"eval"}
```

使用合成输入。不要附上摄像头画面、录音、凭据或私人聊天。修改配置时提供前后输出。修改界面时同步两种语言。

## 提交前检查

```sh
python3 -m unittest discover -s tests
python3 benchmark.py
node tests/preview.cjs
```

只有预览测试需要 Node.js。测试使用模拟相机。
