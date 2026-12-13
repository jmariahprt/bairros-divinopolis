@echo off
chcp 65001 >nul
rem Sincroniza o PC com o GitHub (padrao AGS DEC-30 / BDV DEC-02): o Claude faz commit e push na dev;
rem este arquivo traz as mudancas para a pasta do PC. So avanca (fast-forward): nunca sobrescreve trabalho local.
cd /d "%~dp0.."
where git >nul 2>nul || (echo Git nao encontrado no PATH. & pause & exit /b 1)
echo [1/3] Buscando o GitHub...
git fetch --prune origin
if errorlevel 1 (echo Falhou o fetch. Confira a internet e o login do GitHub. & pause & exit /b 1)
echo [2/3] Atualizando a branch dev...
git checkout -q dev
if errorlevel 1 (echo Nao consegui ir para a dev: ha mudancas locais. Nada foi alterado. Mostre esta tela ao Claude. & git status --short & pause & exit /b 1)
git pull --ff-only -q origin dev
if errorlevel 1 (echo PAROU: o PC tem mudancas que o GitHub nao tem. Nada foi sobrescrito. Mostre esta tela ao Claude. & git status --short & pause & exit /b 1)
echo [3/3] Atualizando a branch main (so avanca)...
git fetch -q origin main:main
echo.
git log --oneline -3
git status --short
echo.
echo Pronto. PC igual ao GitHub.
pause
