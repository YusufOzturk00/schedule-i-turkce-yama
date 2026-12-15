@echo off
setlocal EnableExtensions
chcp 65001 >nul
title Schedule I Turkce Yama - Game Pass
set "BEKLENEN=0.4.808.0"
set "HERE=%~dp0"
set "SRC=%HERE%yama_dosyalari\StreamingAssets\aa"
set "GAME=%~1"
if not defined GAME if exist "%HERE%Schedule I.exe" set "GAME=%HERE:~0,-1%"

echo ==============================================
echo  Schedule I Turkce Yama (Xbox Game Pass / PC)
echo  Oyun surumu: %BEKLENEN%
echo ==============================================
echo.

if defined GAME goto :gamegiven
for %%D in (C D E F G H I J K L M N O P Q R S T U V W X Y Z) do if not defined GAME if exist "%%D:\XboxGames\Schedule I\Content\Schedule I.exe" set "GAME=%%D:\XboxGames\Schedule I\Content"
if defined GAME goto :gamegiven
echo Oyun otomatik bulunamadi.
echo Oyunun "Content" klasorunun yolunu yapistir (icinde "Schedule I.exe" olan klasor):
set /p "GAME=Yol: "
:gamegiven
set "GAME=%GAME:"=%"
if "%GAME:~-1%"=="\" set "GAME=%GAME:~0,-1%"
if exist "%GAME%\Schedule I.exe" goto :found
echo HATA: Bu klasorde Schedule I.exe yok: %GAME%
goto :bitti
:found
echo Oyun klasoru: %GAME%

tasklist /fi "imagename eq Schedule I.exe" 2>nul | find /i "Schedule I.exe" >nul
if errorlevel 1 goto :kapali
echo HATA: Oyun acik. Once oyunu tamamen kapat, sonra tekrar calistir.
goto :bitti
:kapali

set "SURUM="
set "CFG=%GAME%\MicrosoftGame.config"
for /f "usebackq delims=" %%V in (`powershell -NoProfile -Command "try{([xml](Get-Content -LiteralPath $env:CFG)).Game.Identity.Version}catch{''}"`) do set "SURUM=%%V"
echo Oyun surumu: %SURUM%
if /i "%SURUM%"=="%BEKLENEN%" goto :surumok
echo.
echo HATA: Bu yama sadece %BEKLENEN% surumu icin. Senin surumun: %SURUM%
echo Yanlis surume kurmak oyunu bozabilir, bu yuzden kurulum DURDURULDU.
echo Yeni surum icin yamanin guncellenmesini bekle.
goto :bitti
:surumok

set "AA=%GAME%\Schedule I_Data\StreamingAssets\aa"
set "YEDEK=%HERE%yedek_orijinal"
if exist "%YEDEK%\catalog.json" goto :yedekvar
echo Orijinal dosyalar yedekleniyor...
mkdir "%YEDEK%\StandaloneWindows64" 2>nul
copy /y "%AA%\catalog.json" "%YEDEK%\catalog.json" >nul
if errorlevel 1 goto :hata
for %%F in ("%SRC%\StandaloneWindows64\*.bundle") do copy /y "%AA%\StandaloneWindows64\%%~nxF" "%YEDEK%\StandaloneWindows64\%%~nxF" >nul
goto :kopyala
:yedekvar
echo Yedek zaten var, uzerine yazilmiyor.

:kopyala
echo Yama dosyalari kopyalaniyor...
copy /y "%SRC%\catalog.json" "%AA%\catalog.json" >nul
if errorlevel 1 goto :hata
for %%F in ("%SRC%\StandaloneWindows64\*.bundle") do copy /y "%%F" "%AA%\StandaloneWindows64\%%~nxF" >nul
if errorlevel 1 goto :hata

echo.
echo TAMAM! Yama kuruldu.
echo Oyunu ac: Ayarlar - Dil - "Turkce" (Italiano gorunurse onu sec).
echo Geri almak icin KALDIR.bat dosyasini calistir.
goto :bitti

:hata
echo.
echo HATA: Dosya kopyalanamadi. Oyunu kapat, bat dosyasina sag tik - Yonetici olarak calistir dene.

:bitti
echo.
pause
endlocal
