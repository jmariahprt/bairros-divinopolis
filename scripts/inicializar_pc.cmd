@echo off
chcp 65001 >nul
rem USO UNICO (13/12/2026, BDV DEC-02): liga a pasta G:\!jmariah_2k26\divinopolis\mapa ao repositorio
rem github.com/jmariahprt/bairros-divinopolis (branch dev) e guarda os arquivos soltos em _entrada\.
rem Nao apaga nada. Nao mexe no GitHub Pages. Para se a pasta ja tiver .git.
cd /d "%~dp0"
if exist .git (echo Esta pasta ja tem .git: ja foi inicializada. Nada a fazer. & pause & exit /b 1)
where git >nul 2>nul || (echo Git nao encontrado no PATH. & pause & exit /b 1)

echo [1/5] Guardando os arquivos soltos em _entrada\ (nada e apagado)...
if not exist _entrada mkdir _entrada
for %%E in (webp jpg jpeg png html txt pdf md) do if exist "*.%%E" move /y "*.%%E" _entrada\ >nul
dir /b _entrada

echo [2/5] Criando o .git e ligando ao GitHub...
git init -q
git remote add origin https://github.com/jmariahprt/bairros-divinopolis.git
echo [3/5] Trazendo o GitHub (pode pedir login)...
git fetch origin
if errorlevel 1 (echo Falhou o fetch. Confira a internet e o login do GitHub e rode de novo. & rmdir /s /q .git & pause & exit /b 1)
echo [4/5] Colocando a branch dev na pasta...
git checkout -q -b dev --track origin/dev
if errorlevel 1 (echo Falhou o checkout da dev. Mostre esta tela ao Claude. & pause & exit /b 1)
git branch -q main origin/main
git branch -q --set-upstream-to=origin/main main
echo [5/5] Instalando a verificacao automatica de segredos (pre-commit)...
copy /y scripts\pre-commit .git\hooks\pre-commit >nul
echo.
git log --oneline -3
git status --short
echo.
echo Pronto. Diga ao Claude: "pasta do mapa inicializada".
echo Este arquivo (inicializar_pc.cmd da raiz) nao vai para o Git; pode apaga-lo depois.
pause
