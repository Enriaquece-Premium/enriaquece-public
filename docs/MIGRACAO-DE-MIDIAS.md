# Migração de mídia: público versus privado

Público: identidade visual e mídias estáticas aprovadas.
Privado: PHP, CMS, API, schema/migrations SQL e CSVs de suporte.
Fora de ambos: banco de dados real, .env, senhas, sessões, logs, backups, originais internos e informações de clientes.

## Fluxo
1. Importar via GitHub Actions as pastas uploads/media e uploads/official-packages do staging, sem baixar uploads/official-package-source nem storage/original-media.
2. Transformar em WebP com EXIF removido, até 1800×1800, gerar manifesto.
3. Revisar direitos de reprodução e as imagens no Pull Request antes do merge.
4. Hospedar as imagens aprovadas em caminho estático controlado e testar as URLs.
5. Migrar referências por lotes no sistema privado e preservar os URLs legados até validação completa.

O workflow usa Environment media-import, Secrets DEPLOY_FTP_HOST, DEPLOY_FTP_USER, DEPLOY_FTP_PASSWORD e Variables DEPLOY_REMOTE_DIR, DEPLOY_FTP_PORT. Prefira usuário FTPS somente leitura restrito às pastas de mídia.

O GitHub não se torna automaticamente a hospedagem pública das imagens quando elas são versionadas.