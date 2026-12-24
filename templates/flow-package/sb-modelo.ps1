$ErrorActionPreference='Stop'
Add-Type -AssemblyName System.Drawing
$SER='C:\Users\Evellyn\TSBU_codex\SERIES_001_THE_SPACE_BETWEEN_US'
$OUT="$SER\05_STORYBOARDS\S01SP01_FLOW"
$IMG="$SER\06_GENERATED_ASSETS\IMAGES"
$W="C:\Users\Evellyn\AppData\Local\Temp\claude\s\687489327427\scratchpad\gen_sp01\frames"
New-Item -ItemType Directory -Force $W | Out-Null; Remove-Item "$W\*" -Force -ErrorAction SilentlyContinue
$j = [IO.File]::ReadAllText("$OUT\shots.json",[Text.Encoding]::UTF8) | ConvertFrom-Json
$gs = $j.geracoes
$fB = New-Object Drawing.Font('Segoe UI',20,[Drawing.FontStyle]::Bold)
$gold=[Drawing.Color]::FromArgb(245,215,120)
function Draw-Cover($g,$src,$x,$y,$w,$h){ $im=[Drawing.Image]::FromFile($src); $s=[Math]::Max($w/$im.Width,$h/$im.Height); $sw=$w/$s; $sh=$h/$s; $sx=($im.Width-$sw)/2; $sy=($im.Height-$sh)/2; $g.DrawImage($im,(New-Object Drawing.RectangleF $x,$y,$w,$h),(New-Object Drawing.RectangleF $sx,$sy,$sw,$sh),[Drawing.GraphicsUnit]::Pixel); $im.Dispose() }
$list = New-Object Text.StringBuilder
$n=0
foreach($s in $gs){
 $n++
 $b=New-Object Drawing.Bitmap(1280,720); $g=[Drawing.Graphics]::FromImage($b); $g.InterpolationMode='HighQualityBicubic'; $g.TextRenderingHint='AntiAlias'
 Draw-Cover $g "$IMG\$($s.kf)" 0 0 1280 720
 $br=New-Object Drawing.SolidBrush ([Drawing.Color]::FromArgb(170,0,0,0)); $g.FillRectangle($br,0,640,1280,80)
 $g.DrawString("$($s.sh) · $($s.dur) s · $($s.cap)",$fB,(New-Object Drawing.SolidBrush $gold),20,660)
 $p="$W\f{0:00}.png" -f $n; $b.Save($p,[Drawing.Imaging.ImageFormat]::Png); $g.Dispose(); $b.Dispose()
 [void]$list.AppendLine("file '$($p.Replace('\','/'))'"); [void]$list.AppendLine("duration $($s.dur)")
}
[void]$list.AppendLine("file '$($p.Replace('\','/'))'")
[IO.File]::WriteAllText("$W\list.txt",$list.ToString(),(New-Object Text.UTF8Encoding $false))
$cols=6; $tw=300; $th=169; $cap=58; $pad=10; $head=70
$rows=[Math]::Ceiling($gs.Count/$cols)
$SW=$cols*($tw+$pad)+$pad; $SH=$head+$rows*($th+$cap+$pad)+$pad
$b=New-Object Drawing.Bitmap($SW,$SH); $g=[Drawing.Graphics]::FromImage($b); $g.Clear([Drawing.Color]::FromArgb(18,18,18)); $g.InterpolationMode='HighQualityBicubic'; $g.TextRenderingHint='AntiAlias'
$g.DrawString("TSBU · S01SP01 ""Another Time"" · Especial de Natal · Storyboard do Flow V01 · 64 gerações · 40 keyframes · $($j.dur_total) s",(New-Object Drawing.Font('Segoe UI',16,[Drawing.FontStyle]::Bold)),(New-Object Drawing.SolidBrush $gold),$pad,18)
$fs=New-Object Drawing.Font('Segoe UI',10,[Drawing.FontStyle]::Bold); $fs2=New-Object Drawing.Font('Segoe UI',9)
$k=0
foreach($s in $gs){ $c=$k%$cols; $r=[Math]::Floor($k/$cols); $x=$pad+$c*($tw+$pad); $y=$head+$r*($th+$cap+$pad)
 Draw-Cover $g "$IMG\$($s.kf)" $x $y $tw $th
 $g.DrawString("$($s.sh) · $($s.dur) s",$fs,(New-Object Drawing.SolidBrush $gold),$x,$y+$th+2)
 $g.DrawString($s.cap,$fs2,[Drawing.Brushes]::Gainsboro,(New-Object Drawing.RectangleF $x,($y+$th+18),$tw,40)); $k++ }
$enc=[Drawing.Imaging.ImageCodecInfo]::GetImageEncoders() | ? { $_.MimeType -eq 'image/jpeg' }; $ep=New-Object Drawing.Imaging.EncoderParameters 1; $ep.Param[0]=New-Object Drawing.Imaging.EncoderParameter([Drawing.Imaging.Encoder]::Quality,[long]85)
$b.Save("$OUT\TSBU_S01SP01_STORYBOARD-FLOW_V01.jpg",$enc,$ep); $g.Dispose(); $b.Dispose()
& 'C:\Users\Evellyn\.editor-video\bin\ffmpeg.exe' -y -loglevel error -f concat -safe 0 -i "$W\list.txt" -vf "fps=24,format=yuv420p" -c:v libx264 -crf 23 -t $j.dur_total -movflags +faststart "$OUT\TSBU_S01SP01_ANIMATIC_V01.mp4"
& 'C:\Users\Evellyn\.editor-video\bin\ffprobe.exe' -v error -show_entries format=duration -of csv=p=0 "$OUT\TSBU_S01SP01_ANIMATIC_V01.mp4"
