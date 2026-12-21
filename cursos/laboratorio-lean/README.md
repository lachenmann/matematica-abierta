# Revisión local del Laboratorio de Lean

La vista previa requiere Quarto, Git, Node.js 24 o superior con npm y Elan. Los comandos son para PowerShell. El servidor usa Lean 4.34.0 y un proyecto con la biblioteca básica de Lean, sin Mathlib.

## Preparar lean4web

Desde la raíz de Matemática Abierta, ejecuta este bloque una vez. Usa una carpeta hermana llamada `lean4web-preview`. Puedes elegir otra carpeta fuera del repositorio asignando una ruta distinta a `$leanWebDir`.

```powershell
$leanWebDir = Join-Path (Split-Path (Get-Location).Path -Parent) 'lean4web-preview'
if (Test-Path -LiteralPath $leanWebDir) { throw 'Elige una carpeta nueva para esta preparación.' }
git clone https://github.com/leanprover-community/lean4web.git $leanWebDir
git -C $leanWebDir checkout --detach 65748d8228a752e9773e5724c298d0efd81ee39d
elan toolchain install leanprover/lean4:v4.34.0

Push-Location $leanWebDir
$env:CYPRESS_INSTALL_BINARY = '0'
$env:VITE_COLLAB = 'false'
npm ci --no-audit --no-fund
npm run build:client

$project = Join-Path $leanWebDir 'PreviewProjects/Core434'
New-Item -ItemType Directory -Force -Path $project | Out-Null
Set-Content "$project/lean-toolchain" -Encoding ascii 'leanprover/lean4:v4.34.0'
Set-Content "$project/leanweb-config.json" -Encoding ascii '{"name":"_LeanVers_ (core)","default":true}'
Set-Content "$project/lakefile.toml" -Encoding ascii @'
name = "Core434"
defaultTargets = ["Core434"]

[[lean_lib]]
name = "Core434"
'@
Set-Content "$project/Core434.lean" -Encoding ascii '-- Lean core only.'
Push-Location $project
lean --version
lake build
Pop-Location

# Limita la escucha del servidor HTTP a este equipo.
$server = Join-Path $leanWebDir 'server/index.mjs'
$source = [IO.File]::ReadAllText($server)
$original = 'app.listen(PORT, () => console.log(`HTTP on port ${PORT}`))'
$loopback = 'app.listen(Number(PORT), ''127.0.0.1'', () => console.log(`HTTP on port ${PORT}`))'
if (-not $source.Contains($original)) { throw 'Revisa la revisión de lean4web indicada arriba.' }
[IO.File]::WriteAllText($server, $source.Replace($original, $loopback))
Pop-Location
```

## Abrir la vista previa

En una terminal situada en la carpeta de lean4web, inicia el servidor local y déjalo en ejecución.

```powershell
$env:NODE_ENV = 'development'
$env:PROJECTS_BASE_PATH = 'PreviewProjects'
$env:VITE_COLLAB = 'false'
$env:PORT = '4340'
node server/index.mjs
```

En otra terminal, desde la raíz de Matemática Abierta, ejecuta lo siguiente.

```powershell
quarto preview cursos/laboratorio-lean --profile lean-local --render html --port 4444
```

Abre la lección en [la vista previa de Quarto](http://localhost:4444/hipotesis-y-metas.html). El perfil `lean-local` cambia solo el destino del iframe. Si ya existe un `_quarto.yml.local` de una revisión anterior, aparta primero ese archivo. El enlace **Abrir en otra pestaña** sigue apuntando a Lean Web público. Detén los dos procesos con Ctrl+C al terminar.

## Comprobaciones para revisión

- **Verificadas con la instancia local, en escritorio y a 390 px.** Al abrir la lección, el panel carga `P → P`. Añade `intro h` antes de `skip`, comprueba `⊢ P` y sustituye `skip` por `exact h`. Lean debe mostrar `No goals`.
- **Verificadas con la instancia local, en escritorio y a 390 px.** Carga el ejercicio 1 y comprueba que `exact h.right` cierre `⊢ Q`. Carga el ejercicio 2, comprueba que `constructor` abra `⊢ Q` y luego `⊢ P`, y cierra ambas con `exact h.right` y `exact h.left` en ese orden. A 390 px cada botón lleva al panel. Al cargar una práctica se reemplaza el código del panel.
- **Verificada en Lean Web público en una pestaña directa.** El revisor confirmó el 8 de diciembre de 2026 que, tras `intro h`, apareció `⊢ P`, y que `exact h` cerró la prueba sin errores. [Ver la prueba completada](https://live.lean-lang.org/?mobile=true#codez=KYDwhgtgDgNsAEAKACvAXPZAnA9lAlOpvIEmExaAvPAEYCeAUPPAJYB2ALrvABaPyhgAxux5A).
- **Verificada en el iframe de la lección con Lean Web público.** El revisor confirmó que en la vista previa sin `--profile lean-local`, `intro h` mostró `h : P` y `⊢ P`. Al sustituir `skip` por `exact h`, Lean mostró `No goals` sin errores.
