@echo off
setlocal EnableExtensions
chcp 65001 >nul
title Schedule I Turkce Yama - Kaldir
set "HERE=%~dp0"
set "YEDEK=%HERE%yedek_orijinal"
set "GAME=%~1"
if not defined GAME if exist "%HERE%Schedule I.exe" set "GAME=%HERE:~0,-1%"
if defined GAME goto :gamegiven
for %%D in (C D E F G H I J K L M N O P Q R S T U V W X Y Z) do if not defined GAME if exist "%%D:\XboxGames\Schedule I\Content\Schedule I.exe" set "GAME=%%D:\XboxGames\Schedule I\Content"
if defined GAME goto :gamegiven
set /p "GAME=Oyunun Content klasor yolu: "
:gamegiven
set "GAME=%GAME:"=%"
if "%GAME:~-1%"=="\" set "GAME=%GAME:~0,-1%"
if exist "%GAME%\Schedule I.exe" goto :found
echo HATA: Oyun bulunamadi: %GAME%
goto :bitti
:found
if exist "%YEDEK%\catalog.json" goto :yedekvar
echo Yedek bulunamadi. Xbox uygulamasindan oyunu Onar / Yeniden yukle ile eski haline dondurebilirsin.
goto :bitti
:yedekvar
set "AA=%GAME%\Schedule I_Data\StreamingAssets\aa"
copy /y "%YEDEK%\catalog.json" "%AA%\catalog.json" >nul
if errorlevel 1 goto :hata
for %%F in ("%YEDEK%\StandaloneWindows64\*.bundle") do copy /y "%%F" "%AA%\StandaloneWindows64\%%~nxF" >nul
if errorlevel 1 goto :hata
echo Yama kaldirildi, orijinal dosyalar geri yuklendi.
goto :bitti
:hata
echo HATA: Kopyalanamadi. Oyunu kapat ve tekrar dene.
:bitti
echo.
pause
endlocal
