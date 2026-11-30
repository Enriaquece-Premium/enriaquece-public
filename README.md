# Enriaquece — ativos públicos

Aqui ficam apenas imagens estáticas e arquivos aprovados para divulgação pública. O PHP, painel administrativo, banco e regras de negócio pertencem ao repositório **privado** Enriaquece-Premium/enriaquece-premium.

## Destinos
- assets/img/brand/ — logotipos aprovados.
- assets/img/heroes/ — banners e imagens institucionais aprovados.
- assets/catalogo/ — imagens WebP de produtos, após revisão.
- assets/pacotes/ — imagens de pacotes, após revisão.
- MANIFESTO-MIDIAS.csv — caminhos originais e variantes otimizadas.

## Importar sem usar FTP manual
Actions > **Importar mídias da hospedagem para revisão**. Após configurar as credenciais FTPS uma única vez no Environment media-import, o workflow baixa somente as mídias de produto permitidas, converte em WebP e abre um Pull Request para revisão.

A importação não faz deploy do site nem altera URLs. Fotos de terceiros precisam ter direitos de redistribuição revisados antes de integrar o PR. GitHub é a origem versionada, não uma CDN de produção.