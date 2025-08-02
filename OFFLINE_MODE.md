
# 离线模式使用说明

如果无法下载 CrossEncoder 模型，应用仍然可以在没有重排序功能的情况下运行。

## 解决方案

1. **禁用重排序功能**：
   - 在应用的侧边栏中取消勾选 "Enable Neural Reranking"
   - 应用将使用 BM25 + FAISS 混合检索，不使用神经网络重排序

2. **手动下载模型**：
   - 访问: https://huggingface.co/cross-encoder/ms-marco-MiniLM-L-6-v2
   - 下载所有文件到本地目录
   - 修改 app.py 中的模型路径

3. **使用替代模型**：
   - 可以尝试其他可用的 cross-encoder 模型
   - 修改 CROSS_ENCODER_MODEL 变量

## 性能影响

- 没有重排序：检索精度略有下降，但速度更快
- 有重排序：检索精度更高，但需要额外计算时间

建议在网络条件允许时下载模型以获得最佳性能。
