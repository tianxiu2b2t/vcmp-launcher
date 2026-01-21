from pathlib import Path
import subprocess
import os
import sys
import argparse
import shutil
from typing import List


def is_windows() -> bool:
    """判断当前操作系统是否为Windows"""
    return os.name == "nt" or sys.platform.startswith("win")


def get_build_command(project: str, debug: bool, target: str) -> List[str]:
    """构建cargo build命令"""
    cmd = ["cargo", "build"]

    # 添加目标平台参数
    if target:
        cmd.extend(["--target", target])

    # 添加二进制名称参数
    if project:
        cmd.extend(["--bin", project])

    # 添加发布模式参数
    if not debug:
        cmd.append("--release")

    return cmd


def cargo_build(project: str, debug: bool, target: str) -> None:
    """执行cargo build构建项目"""
    cmd = get_build_command(project, debug, target)
    try:
        print(f"执行构建命令: {' '.join(cmd)}")
        subprocess.run(
            cmd, check=True#, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True
        )
    except subprocess.CalledProcessError as e:
        print(f"构建失败: {e.stderr or e.stdout}")
        sys.exit(1)


def copy_binary(
    root_dir: Path, project: str, debug: bool, target: str, run_dir: Path
) -> Path:
    """复制二进制文件到运行目录"""
    # 构建目标文件路径
    target_dir = root_dir / "target"
    if target:
        target_dir /= target

    build_type = "debug" if debug else "release"
    exe_suffix = ".exe" if is_windows() else ""
    source_path = target_dir / build_type / f"{project}{exe_suffix}"

    # 检查源文件是否存在
    if not source_path.exists():
        raise FileNotFoundError(f"构建产物不存在: {source_path}")

    # 复制文件到运行目录
    dest_path = run_dir / source_path.name
    shutil.copy2(source_path, dest_path)  # 保留元数据的复制
    return dest_path


def run_binary(bin_path: Path, args: List[str]) -> None:
    """运行二进制文件"""
    # 在Windows上直接使用文件名，在类Unix上需要./前缀
    cmd = [str(bin_path)] if is_windows() else [f"./{bin_path.name}"]
    cmd.extend(args)

    try:
        print(f"运行命令: {' '.join(cmd)}")
        subprocess.run(
            cmd, check=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True
        )
    except subprocess.CalledProcessError as e:
        print(f"运行失败: {e.stderr or e.stdout}")
        sys.exit(1)


def main():
    # 解析命令行参数
    parser = argparse.ArgumentParser(description="构建并运行Rust项目的工具")
    parser.add_argument("project", help="Rust项目名称（二进制目标）")
    parser.add_argument(
        "--debug", action="store_true", help="使用调试模式构建（默认使用release模式）"
    )
    parser.add_argument(
        "--target", help="指定构建目标平台（如x86_64-unknown-linux-gnu）"
    )
    parser.add_argument(
        "--args", nargs=argparse.REMAINDER, help="传递给二进制文件的参数"
    )
    args = parser.parse_args()

    # 基础路径设置
    root_dir = Path(__file__).parent.parent.resolve()
    run_dir = root_dir / "run" / args.project
    run_dir.mkdir(parents=True, exist_ok=True)

    try:
        # 构建项目
        cargo_build(args.project, args.debug, args.target)

        # 复制二进制文件
        bin_path = copy_binary(root_dir, args.project, args.debug, args.target, run_dir)

        # 设置执行权限（类Unix系统）
        if not is_windows():
            bin_path.chmod(0o755)

        # 切换到运行目录并执行
        os.chdir(run_dir)
        run_binary(bin_path, args.args or [])

    except FileNotFoundError as e:
        print(f"文件错误: {e}")
        sys.exit(1)
    except PermissionError:
        print("权限错误: 无法访问文件或目录")
        sys.exit(1)
    except KeyboardInterrupt:
        print("\n用户中断操作")
        sys.exit(0)


if __name__ == "__main__":
    main()
