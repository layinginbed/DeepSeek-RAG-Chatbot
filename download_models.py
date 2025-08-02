#!/usr/bin/env python3
"""
强化版模型预下载脚本
支持多种下载方式，确保 CrossEncoder 模型能够成功下载到本地
"""

import os
import sys
import torch
import requests
import json
import subprocess
from pathlib import Path
from dotenv import load_dotenv, find_dotenv

def check_dependencies():
    """检查并安装必要的依赖"""
    print("🔍 检查依赖...")
    
    required_packages = [
        'huggingface_hub',
        'sentence_transformers', 
        'torch',
        'transformers'
    ]
    
    missing_packages = []
    for package in required_packages:
        try:
            __import__(package.replace('-', '_'))
            print(f"✅ {package} 已安装")
        except ImportError:
            missing_packages.append(package)
            print(f"❌ {package} 未安装")
    
    if missing_packages:
        print(f"\n📦 安装缺失的包: {', '.join(missing_packages)}")
        try:
            subprocess.check_call([sys.executable, '-m', 'pip', 'install'] + missing_packages)
            print("✅ 依赖安装完成")
        except subprocess.CalledProcessError as e:
            print(f"❌ 依赖安装失败: {e}")
            return False
    
    return True

def method1_sentence_transformers():
    """方法1: 使用 sentence-transformers 直接下载"""
    print("\n🚀 方法1: 使用 sentence-transformers 下载...")
    
    try:
        from sentence_transformers import CrossEncoder
        
        model_name = "cross-encoder/ms-marco-MiniLM-L-6-v2"
        device = "cuda" if torch.cuda.is_available() else "cpu"
        
        print(f"📦 模型: {model_name}")
        print(f"📱 设备: {device}")
        
        # 设置环境变量
        os.environ['HF_HUB_DISABLE_TELEMETRY'] = '1'
        os.environ['TRANSFORMERS_OFFLINE'] = '0'
        
        print("⬇️  正在下载模型...")
        reranker = CrossEncoder(model_name, device=device)
        
        # 测试模型
        print("🧪 测试模型...")
        test_pairs = [
            ["What is the capital of France?", "Paris is the capital of France."],
            ["What is the capital of France?", "London is a city in England."]
        ]
        scores = reranker.predict(test_pairs)
        print(f"✅ 测试成功! 分数: {scores}")
        
        return True, reranker
        
    except Exception as e:
        print(f"❌ 方法1失败: {e}")
        return False, None

def method2_huggingface_hub():
    """方法2: 使用 huggingface_hub 下载"""
    print("\n🚀 方法2: 使用 huggingface_hub 下载...")
    
    try:
        from huggingface_hub import snapshot_download
        
        model_name = "cross-encoder/ms-marco-MiniLM-L-6-v2"
        cache_dir = os.path.expanduser("~/.cache/huggingface/hub")
        
        print(f"📦 模型: {model_name}")
        print(f"📁 缓存目录: {cache_dir}")
        
        print("⬇️  正在下载模型文件...")
        local_dir = snapshot_download(
            repo_id=model_name,
            cache_dir=cache_dir,
            resume_download=True
        )
        
        print(f"✅ 模型下载到: {local_dir}")
        
        # 验证下载
        from sentence_transformers import CrossEncoder
        device = "cuda" if torch.cuda.is_available() else "cpu"
        reranker = CrossEncoder(model_name, device=device)
        
        print("🧪 测试模型...")
        test_pairs = [
            ["What is the capital of France?", "Paris is the capital of France."],
            ["What is the capital of France?", "London is a city in England."]
        ]
        scores = reranker.predict(test_pairs)
        print(f"✅ 测试成功! 分数: {scores}")
        
        return True, reranker
        
    except Exception as e:
        print(f"❌ 方法2失败: {e}")
        return False, None

def method3_manual_download():
    """方法3: 手动下载模型文件"""
    print("\n🚀 方法3: 手动下载模型文件...")
    
    try:
        model_name = "cross-encoder/ms-marco-MiniLM-L-6-v2"
        base_url = f"https://huggingface.co/{model_name}/resolve/main"
        
        # 创建本地模型目录
        local_model_dir = Path.home() / ".cache" / "huggingface" / "transformers" / f"models--{model_name.replace('/', '--')}"
        local_model_dir.mkdir(parents=True, exist_ok=True)
        
        # 需要下载的文件列表
        files_to_download = [
            "config.json",
            "pytorch_model.bin", 
            "tokenizer_config.json",
            "tokenizer.json",
            "vocab.txt"
        ]
        
        print(f"📁 本地目录: {local_model_dir}")
        
        session = requests.Session()
        session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        })
        
        for filename in files_to_download:
            file_url = f"{base_url}/{filename}"
            local_file = local_model_dir / filename
            
            if local_file.exists():
                print(f"✅ {filename} 已存在")
                continue
            
            print(f"⬇️  下载 {filename}...")
            try:
                response = session.get(file_url, stream=True, timeout=30)
                response.raise_for_status()
                
                with open(local_file, 'wb') as f:
                    for chunk in response.iter_content(chunk_size=8192):
                        f.write(chunk)
                
                print(f"✅ {filename} 下载完成")
                
            except Exception as e:
                print(f"❌ {filename} 下载失败: {e}")
                continue
        
        # 验证下载
        print("🧪 验证下载的模型...")
        from sentence_transformers import CrossEncoder
        device = "cuda" if torch.cuda.is_available() else "cpu"
        reranker = CrossEncoder(str(local_model_dir), device=device)
        
        test_pairs = [
            ["What is the capital of France?", "Paris is the capital of France."],
            ["What is the capital of France?", "London is a city in England."]
        ]
        scores = reranker.predict(test_pairs)
        print(f"✅ 测试成功! 分数: {scores}")
        
        return True, reranker
        
    except Exception as e:
        print(f"❌ 方法3失败: {e}")
        return False, None

def check_model_cache():
    """检查模型缓存"""
    print("🔍 检查现有模型缓存...")
    
    cache_dirs = [
        Path.home() / ".cache" / "huggingface" / "transformers",
        Path.home() / ".cache" / "huggingface" / "hub", 
        Path.home() / ".cache" / "torch" / "sentence_transformers"
    ]
    
    for cache_dir in cache_dirs:
        if cache_dir.exists():
            print(f"📁 检查: {cache_dir}")
            for item in cache_dir.iterdir():
                if "ms-marco" in item.name.lower() or "minilm" in item.name.lower():
                    print(f"  ✅ 找到: {item.name}")
                    return True
    
    print("❌ 未找到现有缓存")
    return False

def main():
    """主函数"""
    print("=" * 70)
    print("🤖 DeepSeek RAG Chatbot - 强化版模型下载器")
    print("=" * 70)
    
    # 检查依赖
    if not check_dependencies():
        print("❌ 依赖检查失败!")
        sys.exit(1)
    
    # 加载环境变量
    load_dotenv(find_dotenv())
    
    # 检查现有缓存
    if check_model_cache():
        print("\n💡 检测到现有模型缓存")
        choice = input("是否重新下载? (y/N): ").strip().lower()
        if choice not in ['y', 'yes']:
            print("✅ 使用现有缓存")
            return
    
    print("\n🚀 开始下载 CrossEncoder 模型...")
    
    # 尝试多种下载方法
    methods = [
        ("sentence-transformers", method1_sentence_transformers),
        ("huggingface_hub", method2_huggingface_hub), 
        ("手动下载", method3_manual_download)
    ]
    
    for method_name, method_func in methods:
        print(f"\n{'='*50}")
        print(f"尝试方法: {method_name}")
        print(f"{'='*50}")
        
        success, model = method_func()
        if success:
            print(f"\n🎉 成功! 使用方法: {method_name}")
            print("✅ CrossEncoder 模型已准备就绪!")
            print("🚀 现在可以运行: streamlit run app.py")
            return
    
    print("\n" + "=" * 70)
    print("❌ 所有下载方法都失败了!")
    print("💡 请检查网络连接或尝试以下解决方案:")
    print("1. 使用VPN或更换网络环境")
    print("2. 手动从 https://huggingface.co/cross-encoder/ms-marco-MiniLM-L-6-v2 下载")
    print("3. 联系技术支持获取离线模型包")
    print("=" * 70)
    sys.exit(1)

if __name__ == "__main__":
    main()
