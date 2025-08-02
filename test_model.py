#!/usr/bin/env python3
"""
测试本地缓存的 CrossEncoder 模型是否能正常工作
"""

import os
import torch
from pathlib import Path
from sentence_transformers import CrossEncoder

def test_local_model():
    """测试本地缓存的模型"""
    print("🧪 测试本地缓存的 CrossEncoder 模型...")
    
    # 模型配置
    CROSS_ENCODER_MODEL = "cross-encoder/ms-marco-MiniLM-L-6-v2"
    device = "cuda" if torch.cuda.is_available() else "cpu"
    
    print(f"📱 设备: {device}")
    print(f"📦 模型: {CROSS_ENCODER_MODEL}")
    
    # 检查本地缓存
    cache_dir = Path.home() / ".cache" / "huggingface" / "transformers" / f"models--{CROSS_ENCODER_MODEL.replace('/', '--')}"
    
    print(f"📁 缓存目录: {cache_dir}")
    print(f"📁 缓存存在: {cache_dir.exists()}")
    
    if cache_dir.exists():
        print("📂 缓存文件:")
        for file in cache_dir.iterdir():
            print(f"  - {file.name}")
    
    try:
        # 方法1: 使用本地缓存路径
        if cache_dir.exists():
            print("\n🚀 方法1: 使用本地缓存路径...")
            reranker = CrossEncoder(str(cache_dir), device=device)
            print("✅ 本地缓存加载成功!")
        else:
            print("\n🚀 方法2: 使用模型名称...")
            reranker = CrossEncoder(CROSS_ENCODER_MODEL, device=device)
            print("✅ 在线模型加载成功!")
        
        # 测试模型功能
        print("\n🧪 测试模型功能...")
        test_pairs = [
            ["What is the capital of France?", "Paris is the capital of France."],
            ["What is the capital of France?", "London is a city in England."],
            ["Python programming", "Python is a high-level programming language."],
            ["Python programming", "A python is a type of snake."]
        ]
        
        scores = reranker.predict(test_pairs)
        print(f"✅ 测试成功!")
        
        for i, (pair, score) in enumerate(zip(test_pairs, scores)):
            print(f"  {i+1}. 查询: '{pair[0]}' | 文档: '{pair[1]}' | 分数: {score:.4f}")
        
        print(f"\n🎉 CrossEncoder 模型完全正常工作!")
        print(f"📊 模型设备: {reranker.device}")
        
        return True
        
    except Exception as e:
        print(f"❌ 模型测试失败: {e}")
        return False

def test_app_integration():
    """测试与应用的集成"""
    print("\n🔗 测试应用集成...")
    
    try:
        # 模拟应用中的加载逻辑
        CROSS_ENCODER_MODEL = "cross-encoder/ms-marco-MiniLM-L-6-v2"
        device = "cuda" if torch.cuda.is_available() else "cpu"
        
        cache_dir = Path.home() / ".cache" / "huggingface" / "transformers" / f"models--{CROSS_ENCODER_MODEL.replace('/', '--')}"
        
        if cache_dir.exists():
            print(f"📁 使用本地缓存模型")
            model_path = str(cache_dir)
        else:
            print(f"🌐 使用在线模型: {CROSS_ENCODER_MODEL}")
            model_path = CROSS_ENCODER_MODEL
        
        reranker = CrossEncoder(model_path, device=device)
        print("✅ 应用集成测试成功!")
        
        # 模拟重排序功能
        query = "What is machine learning?"
        docs = [
            "Machine learning is a subset of artificial intelligence.",
            "Cooking is the art of preparing food.",
            "Deep learning uses neural networks with multiple layers."
        ]
        
        pairs = [[query, doc] for doc in docs]
        scores = reranker.predict(pairs)
        
        # 按分数排序
        ranked_docs = [doc for _, doc in sorted(zip(scores, docs), reverse=True)]
        
        print(f"\n📊 重排序结果:")
        print(f"查询: {query}")
        for i, (doc, score) in enumerate(zip(ranked_docs, sorted(scores, reverse=True))):
            print(f"  {i+1}. {doc} (分数: {score:.4f})")
        
        return True
        
    except Exception as e:
        print(f"❌ 应用集成测试失败: {e}")
        return False

def main():
    """主函数"""
    print("=" * 70)
    print("🤖 CrossEncoder 模型测试")
    print("=" * 70)
    
    # 测试本地模型
    model_ok = test_local_model()
    
    if model_ok:
        # 测试应用集成
        integration_ok = test_app_integration()
        
        if integration_ok:
            print("\n" + "=" * 70)
            print("🎉 所有测试通过!")
            print("✅ CrossEncoder 模型已准备就绪")
            print("🚀 现在可以正常运行 streamlit run app.py")
            print("💡 重排序功能将完全正常工作")
            print("=" * 70)
        else:
            print("\n❌ 应用集成测试失败")
    else:
        print("\n❌ 模型测试失败")
        print("💡 请运行 python download_models.py 重新下载模型")

if __name__ == "__main__":
    main()
