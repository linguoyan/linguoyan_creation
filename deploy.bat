@echo off
chcp 65001 >nul
cd /d "%~dp0"
echo ========================================
echo   GitHub Pages 部署脚本
echo   用户名: linguoyan
echo   仓库名: linguoyan_creation
echo   站点地址: https://linguoyan.github.io/linguoyan_creation/
echo ========================================
echo.
echo 注意：本脚本会把当前文件夹的内容直接推成仓库根目录
echo       （index.html 必须在仓库根目录，否则页面空白）
echo.

where git >nul 2>nul
if %errorlevel% neq 0 (
    echo [错误] 未检测到 Git，请先安装 Git for Windows
    echo 下载地址: https://git-scm.com/download/win
    pause
    exit /b 1
)

if not exist ".git" (
    echo [1/4] 初始化 Git 仓库...
    git init
    git checkout -b main
) else (
    echo [1/4] 已存在 Git 仓库，跳过初始化
)

echo.
echo [2/4] 添加所有文件并提交...
git add -A
git commit -m "更新作品集站点"

echo.
echo [3/4] 配置远程仓库...
git remote remove origin 2>nul
git remote add origin https://github.com/linguoyan/linguoyan_creation.git

echo.
echo [4/4] 推送到 GitHub...
echo.
echo 如果提示输入账号密码：
echo   用户名: linguoyan
echo   密码: GitHub Personal Access Token（不是登录密码）
echo   Token 生成: https://github.com/settings/tokens
echo.
pause
git push -u origin main --force-with-lease

if %errorlevel% neq 0 (
    echo.
    echo [提示] 推送失败常见原因：
    echo   1. Token 无效或没有 repo 权限
    echo   2. 网络无法访问 github.com
    echo.
    echo 备用方案：直接执行
    echo   git push -u origin main
    echo 若提示被拒绝，改为
    echo   git push -u origin main --force
)

echo.
echo ========================================
echo   推送完成
echo   站点地址: https://linguoyan.github.io/linguoyan_creation/
echo   若仍是旧页面，去仓库 Settings -^> Pages 确认
echo   Source 为 Deploy from a branch, 分支 main, 目录 / (root)
echo ========================================
pause
