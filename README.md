# monografia_ufjf_repo_quality_gates

Repositório do **Grupo 2** do experimento de TCC (UFJF) — pipeline Medallion (Bronze, Silver e Gold) no Databricks com **Quality Gates** automatizados:

- **Code/Config Quality Gates (CI):** executados via GitHub Actions em Pull Requests (`check_config_parametrization.py` e validação de sintaxe).
- **Data Quality Gates:** executados no Databricks entre camadas (`src/quality_gates/`).

## Estrutura de Branches
- `main`: produção (`catalog_prod`)
- `dev`: desenvolvimento (`catalog_dev`)
- `feat/*`: branches curtas de desenvolvimento
