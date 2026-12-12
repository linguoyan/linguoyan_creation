@echo off
chcp 936 >nul
setlocal
cd /d "%~dp0"
title 作品集站点发布

echo ========================================
echo   作品集站点发布
echo   仓库: https://github.com/linguoyan/linguoyan_creation
echo   地址: https://linguoyan.github.io/linguoyan_creation/
echo ========================================
echo.

where git >nul 2>nul
if errorlevel 1 goto NOGIT

if exist ".git" goto HASREPO

echo [1/4] 初始化 Git 仓库
git init -b main >nul
goto STAGE

:HASREPO
echo [1/4] 已存在 Git 仓库，跳过初始化

:STAGE
echo.
echo [2/4] 收集本次改动
git add -A
git status -s

echo.
echo [3/4] 生成存档
git commit -m "更新作品集内容"

echo.
echo [4/4] 上传到 GitHub
git remote remove origin >nul 2>nul
git remote add origin https://github.com/linguoyan/linguoyan_creation.git
git push -u origin main

if errorlevel 1 goto PUSHFAIL

echo.
echo ========================================
echo   发布成功
echo   1-2 分钟后打开:
echo   https://linguoyan.github.io/linguoyan_creation/
echo   浏览器里按 Ctrl + F5 强制刷新
echo ========================================
echo.
pause
exit /b 0

:NOGIT
echo [错误] 没有检测到 Git
echo 请先安装: https://git-scm.com/download/win
echo.
pause
exit /b 1

:PUSHFAIL
echo.
echo [上传失败] 常见原因:
echo   1. 需要登录: 用户名 linguoyan, 密码填 Personal Access Token
echo      Token 生成: https://github.com/settings/tokens
echo   2. 网络连不上 github.com
echo   3. 远程有新提交: 先执行 git pull --rebase origin main 再重试
echo.
pause
exit /b 1
