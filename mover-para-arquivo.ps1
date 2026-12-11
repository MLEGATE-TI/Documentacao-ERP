# Move para a pasta Arquivo os documentos que já estão inteiros em um destino (MO, MD, CT-01, CT-02, CT-04 ou R).
# Só MOVE; nunca apaga e nunca sobrescreve. Sem -Executar, só mostra o que faria.
# Uso:  .\mover-para-arquivo.ps1            (mostra)
#       .\mover-para-arquivo.ps1 -Executar  (move)
param([string]$Pasta = 'C:\Users\alber\Downloads\Documentacao-ERP-completa\documentos', [switch]$Executar)
$numeros = @('00', '00b', '15', '16', '17', '18', '19', '20', '22', '23', '24', '25', '27', '28', '30', '31', '32', '33', '34', '35', '36', '37', '39', '40', '41', '42', '43', '44', '46', '47', '48', '49', '50', '51', '52', '53', '54', '55', '56', '57', '58', '84', '85', '86', '88', '89', '91', '93', '94', '95', '96', '97', '98', '99', '100', '101', '102', '103', '104', '105', '106', '107', '108', '110', '111', '112', '113', '114', '115', '116', '117', '118', '119', '120', '121', '122', '123', '124', '125', '126', '127', '128', '129', '130', '131', '132', '133', '134', '135', '136', '137', '138', '139', '140', '141', '142', '143', '144', '145', '146', '147', '148', '149', '150', '152', '153', '154', '155', '156', '157', '158', '159', '160', '161', '162', '163', '164', '165', '166', '167', '168', '169', '170', '171', '172', '173', '174', '175', '176', '177', '178', '179', '180', '181', '182', '183', '184', '185', '186', '187', '189', '190', '191', '192', '193', '194', '195', '196', '197', '198', '199', '200', '201', '202', '203', '204', '205', '206', '207', '208', '209', '210', '211', '212', '213', '214', '215', '216', '217', '218', '219', '220', '221', '222', '223', '224', '225', '226', '227', '228', '229', '230', '231', '232', '233', '234', '235', '236', '237', '238', '239', '240', '241', '242', '243', '244', '245', '247', '248', '249', '250', '254', '251', '252', '253', '255', '256', '257', '258', '259', '260', '261', '262', '263', '264', '265', '266', '267', '268', '269', '270', '272', '273', '274', '275', '276', '277', '278', '279', '280', '281', '282', '283', '284', '285', '286', '287', '290', '291', '292', '293')
$destino = Join-Path $Pasta 'Arquivo'
if ($Executar -and -not (Test-Path $destino)) { New-Item -ItemType Directory -Path $destino | Out-Null }
$movidos = 0; $semArquivo = @()
foreach ($n in $numeros) {
  if ($n -eq '00b') { $padrao = '^00b-' } else { $padrao = '^0*' + [int]$n + '-' }
  if ($n -eq '00') { $padrao = '^00-' }
  $achou = Get-ChildItem -Path $Pasta -File | Where-Object { $_.Name -match $padrao -and $_.Extension -in '.md','.docx' }
  if (-not $achou) { $semArquivo += $n; continue }
  foreach ($f in $achou) {
    if (Test-Path (Join-Path $destino $f.Name)) { Write-Host "já existe no Arquivo: $($f.Name)"; continue }
    if ($Executar) { Move-Item -LiteralPath $f.FullName -Destination $destino } else { Write-Host "moveria: $($f.Name)" }
    $movidos++
  }
}
# Registros R1, R2 e R3 de volume único: obsoletos depois da divisão em volumes (só move se o volume 1 já estiver na pasta)
foreach ($b in @('R1-Validacao-dos-Blocos-1-a-5','R2-Registro-de-Revisoes-3-a-38','R3-Registro-de-Revisoes-39-a-71')) {
  if (-not (Test-Path (Join-Path $Pasta ($b + '-vol1.md')))) { Write-Host "volume 1 de $b ainda não está na pasta; o arquivo antigo fica"; continue }
  foreach ($ext in '.md','.docx') {
    $f = Join-Path $Pasta ($b + $ext)
    if (-not (Test-Path $f)) { continue }
    if (Test-Path (Join-Path $destino ($b + $ext))) { Write-Host "já existe no Arquivo: $b$ext"; continue }
    if ($Executar) { Move-Item -LiteralPath $f -Destination $destino } else { Write-Host "moveria (obsoleto): $b$ext" }
    $movidos++
  }
}
Write-Host "$movidos arquivo(s) $(if ($Executar) { 'movido(s)' } else { 'a mover' }). Sem arquivo na pasta: $($semArquivo -join ', ')"
