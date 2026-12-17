# Separação do site: advocacia e contabilidade

**Não fazer merge deste ramo antes da inscrição na OAB/SC.** Se o merge for feito, as pastas `novo-adv/` e `novo-contabil/` ficam públicas em eriveltonrossi.com.br, e a versão da advocacia já apresenta o autor como advogado.

## O que tem neste ramo

| Pasta | Destino | Conteúdo |
|---|---|---|
| `novo-adv/` | www.eriveltonrossi.adv.br | Página inicial da advocacia, guia de aposentadoria rural, somador de tempo de contribuição, checklist do INSS (rural, incapacidade, BPC), boletim previdenciário (série nova), privacidade e direitos autorais |
| `novo-contabil/` | www.eriveltonrossi.com.br | Página inicial contábil (identidade verde, sem símbolos do Direito), guias de ITR e IR do produtor rural, calculadora de multa, checklist de IRPF e ITR, todas as edições anteriores do boletim, privacidade e direitos autorais |
| `scripts/separar.py` | uso interno | Gera as duas pastas a partir do site atual. Rodar de novo antes do lançamento para incluir os boletins publicados até lá: `python3 scripts/separar.py .` |

O site atual (raiz do repositório) não foi alterado.

## Regras seguidas (Provimento 205/2021 do CFOAB, art. 9º)

- Nenhum dos dois sites cita, divulga ou leva ao outro. A única exceção são duas páginas de redirecionamento técnico no site da contabilidade (`guias/aposentadoria-rural-documentos.html` e `ferramentas/tempo-de-contribuicao.html`), sem conteúdo e com `noindex`, para não perder os links já indexados no Google. Podem ser apagadas depois que o Google reindexar.
- Frases de encaminhamento "a advogado parceiro" foram retiradas dos boletins do site da contabilidade.
- A seção de comentários saiu dos dois sites: o formulário só gravava no navegador de quem escrevia, não enviava nada.

## Checklist de lançamento (depois do compromisso na OAB/SC)

1. [ ] Substituir `OAB/SC nº [inscrição]` pelo número real em `novo-adv/` (busca e troca em todos os arquivos).
2. [ ] Registrar `eriveltonrossi.adv.br` no Registro.br (CPF + comprovação da inscrição) e apontar o DNS no Cloudflare.
3. [ ] Criar um repositório novo (ex.: `eriveltonrossi-adv`) com o conteúdo de `novo-adv/`, ativar o GitHub Pages e conferir o arquivo `CNAME`.
4. [ ] Neste repositório, trocar o conteúdo da raiz pelo de `novo-contabil/` (rodar o script antes, para incluir os boletins novos).
5. [ ] Cadastrar o novo domínio no Google Search Console e enviar os dois `sitemap.xml`.
6. [ ] Definir os canais: número de WhatsApp Business separado para a advocacia e, se possível, perfis de Instagram separados. Hoje os dois sites usam o mesmo número e o mesmo perfil.
7. [ ] Dividir a tarefa agendada do boletim semanal em duas (previdenciário para a advocacia; contabilidade, reforma tributária e meio rural para a contabilidade).
8. [ ] Reabrir o perfil do Google Maps com o nome do escritório.
9. [ ] Revisar o depoimento de cliente de IRPF que existia na seção de comentários: se for real e autorizado, pode voltar ao site da contabilidade em uma seção de depoimentos.
