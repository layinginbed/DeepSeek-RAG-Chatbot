#!/usr/bin/env python3
"""
一键启动脚本
自动检查模型，如果需要则下载，然后启动应用
"""

import os
import sys
import subprocess
from pathlib import Path

def check_model_exists():
    """检查模型是否已下载"""
    cache_dir = Path.home() / ".cache" / "huggingface" / "transformers" / "models--cross-encoder--ms-marco-MiniLM-L-6-v2"
    return cache_dir.exists()

def download_model():
    """下载模型"""
    print("🚀 检测到模型未下载，正在自动下载...")
    try:
        result = subprocess.run([sys.executable, "download_models.py"], 
                              capture_output=True, text=True, timeout=300)
        if result.returncode == 0:
            print("✅ 模型下载成功!")
            return True
        else:
            print(f"❌ 模型下载失败: {result.stderr}")
            return False
    except subprocess.TimeoutExpired:
        print("❌ 下载超时")
        return False
    except Exception as e:
        print(f"❌ 下载出错: {e}")
        return False

def start_streamlit():
    """启动 Streamlit 应用"""
    print("🚀 启动 DeepSeek RAG Chatbot...")
    try:
        subprocess.run([sys.executable, "-m", "streamlit", "run", "app.py"])
    except KeyboardInterrupt:
        print("\n👋 应用已停止")
    except Exception as e:
        print(f"❌ 启动失败: {e}")

def main():
    """主函数"""
    print("=" * 60)
    print("🤖 DeepSeek RAG Chatbot - 一键启动")
    print("=" * 60)
    
    # 检查模型
    if not check_model_exists():
        print("📦 模型未找到，需要先下载...")
        if not download_model():
            print("❌ 无法下载模型，请手动运行: python download_models.py")
            sys.exit(1)
    else:
        print("✅ 模型已就绪!")
    
    # 启动应用
    start_streamlit()

if __name__ == "__main__":
    main()
