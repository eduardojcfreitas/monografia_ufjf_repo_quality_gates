import pathlib
import re
import sys

TARGET_DIRS = [
    pathlib.Path("src/bronze"),
    pathlib.Path("src/silver"),
    pathlib.Path("src/gold"),
]

# Proibe atribuicao fixa: catalog_destino = "catalog_dev" ou "catalog_prod"
HARDCODED_PATTERN = re.compile(
    r'catalog_destino\s*=\s*["\']catalog_(dev|prod)["\']'
)

# Exige leitura parametrizada via dbutils.widgets.get("catalog_destino")
WIDGET_PATTERN = re.compile(
    r'dbutils\.widgets\.get\(\s*["\']catalog_destino["\']\s*\)'
)

errors = []
checked_files = 0

for directory in TARGET_DIRS:
  if not directory.exists():
    continue

  for py_file in sorted(directory.glob("*.py")):
    checked_files += 1
    content = py_file.read_text(encoding="utf-8")

    if HARDCODED_PATTERN.search(content):
      errors.append(
          f"[ERRO] {py_file}: catalog_destino esta fixo (hardcoded). "
          "Use dbutils.widgets.text/get('catalog_destino')."
      )

    if not WIDGET_PATTERN.search(content):
      errors.append(
          f"[ERRO] {py_file}: leitura parametrizada "
          "dbutils.widgets.get('catalog_destino') nao encontrada."
      )

if checked_files == 0:
  print(
      "OK: Nenhum arquivo .py encontrado ainda em src/bronze, src/silver ou"
      " src/gold."
  )
  sys.exit(0)

if errors:
  print("FALHA NO QUALITY GATE DE CONFIGURACAO:")
  for err in errors:
    print(f"  - {err}")
  sys.exit(1)

print(
    f"OK: {checked_files} arquivo(s) validado(s) com catalog_destino"
    " parametrizado."
)
