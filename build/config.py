# -*- coding: utf-8 -*-
"""
Configuração do cliente — Alayza Braga / Plano Dinheiro de Volta (PDV).

Este é o ÚNICO arquivo que precisa ser editado para colocar o funil de um
cliente novo no ar. Todos os marcadores de preenchimento já foram trocados (o build
se recusa a rodar enquanto algum marcador de texto continuar aqui).
Ordem completa: "CHECKLIST DE NOVO CLIENTE" no topo do CLAUDE.md.

Depois de editar, teste localmente:

    python build/build.py --meta-file meta.csv --sales-file sales.csv --out dist/index.html

`build/config.example.py` é a cópia intacta deste modelo — mantenha-o
sem preencher, para restaurar o config.py se precisar começar do zero.
"""
from __future__ import annotations

# ==========================================================================
# 1) PLANILHA(S) DO CLIENTE (Google Sheets)
# ==========================================================================
# SPREADSHEET_ID: o trecho entre /d/ e /edit na URL da planilha
#   (https://docs.google.com/spreadsheets/d/<SPREADSHEET_ID>/edit#gid=...)
# GID_META / GID_SALES: o número depois de "gid=" na URL de cada aba.
# A planilha precisa estar com o link público em modo "Qualquer pessoa com
# o link pode visualizar" (o build lê via export CSV, SOMENTE LEITURA).
SPREADSHEET_ID = "1YpkS9b10vn1_tQla1dlkjXHMYOx0fFdml9wKoHFDiWs"  # planilha "Meta Ads"
# Opcional: se a lista de Compradores estiver em OUTRA planilha, coloque o ID
# dela aqui. Vazio = Compradores na mesma planilha do Meta Ads (padrão).
# Alayza Braga: Vendas fica em planilha separada.
SPREADSHEET_ID_SALES = "1XoxVG2Q0290RH0tS4YVnYo8EFT7fZrM8NsohSkcdJSA"  # aba "Vendas"
# Aba "Meta Ads": Day · Campaign Name · Ad Set Name · Ad Name · Amount Spent ·
#   Impressions · Link Clicks · Checkouts Initiated · Landing Page Views
#   (Landing Page Views adicionada em 17/12/2026; o build casa as colunas por nome).
GID_META = "0"   # aba "Meta Ads"
GID_SALES = "0"  # aba "Vendas"

# ==========================================================================
# 2) REGRAS DE NEGÓCIO
# ==========================================================================
# Fator de imposto aplicado sobre o gasto do Meta Ads quando o toggle
# "Imposto Meta" estiver ligado. Use 1.0 se o cliente não tiver imposto.
# Fator padrão de imposto do Meta (+13,806%).
TAX_FACTOR = 1.13806

# Produto principal do funil (base de Vendas/CAC/ConvCHK/Ticket). Casamento
# por PREFIXO sobre o nome NORMALIZADO (sem acento, minúsculas) da coluna
# Produto da planilha de Compradores — escreva sem acento e em minúsculas.
# Confirmado na 1ª venda (22/12/2026): produto "PDV - PLANO DE DINHEIRO DE VOLTA".
MAIN_PRODUCT_PREFIX = "pdv - plano de dinheiro de volta"

# Qual coluna UTM da planilha de Compradores carrega o Ad Name do Meta:
# "utm_content", "utm_term" ou "utm_medium". Depende do parametrizador de URL
# dos anúncios do cliente — CONFIRA nos dados antes de assumir: a coluna que
# não carrega o anúncio costuma trazer o posicionamento (Instagram_Feed/Stories),
# e casar pela coluna errada zera as atribuições.
AD_UTM_COLUMN = "utm_content"  # confirmado pelo gestor (17/12/2026)

# A planilha de Compradores tem uma coluna de status de pagamento confiável?
# SIM -> False (o build filtra por is_paid()). NÃO (toda linha já é uma compra
# concretizada) -> True (conta todas as linhas como venda paga).
# A aba Vendas tem coluna "status" -> filtra por is_paid().
COUNT_ALL_AS_PAID = False

# Opcional: nome EXATO da coluna de receita na planilha de Compradores.
# Vazio = detecção automática (faturamento > valor da venda > valor ...).
# Alayza Braga: receita = valor LÍQUIDO (a planilha tem valor_bruto e valor_liquido).
REVENUE_COLUMN = "valor_liquido"

# ==========================================================================
# 3) RÓTULOS EXIBIDOS NA INTERFACE
# ==========================================================================
CLIENT_NAME = "Alayza Braga"
CLIENT_SUB = "Funil Venda Direta"
TAX_LABEL = "Imposto Meta ×1,13806"
MAIN_PRODUCT = "Plano Dinheiro de Volta"

# ==========================================================================
# 4) METAS (aba Relatórios) — código de cor de CAC/ROAS
# ==========================================================================
#   • ROAS: quanto MAIOR, melhor  -> desempenho = roas / ROAS_TARGET
#   • CAC : quanto MENOR, melhor  -> desempenho = CAC_TARGET / cac
# Faixas (sobre o desempenho): <REPORT_BAND_LOW vermelho · até 0,99 amarelo ·
#   até REPORT_BAND_HIGH verde · acima disso azul-ciano.
CAC_TARGET = 23.0   # R$ por venda do produto principal
ROAS_TARGET = 1.8   # Faturamento / Gasto
REPORT_BAND_LOW = 0.70
REPORT_BAND_HIGH = 1.30

# ==========================================================================
# 5) IA INSIGHTS (Cloudflare Worker) — ver SETUP-IA.md
# ==========================================================================
# URL pública do Worker (não é secreta). Vazio = aba IA Insights indisponível.
# Preencher depois de publicar o Worker (checklist do CLAUDE.md).
# Worker previsto: alayza-pdv-ia-insights (ver SETUP-IA.md). Preencher a URL
# https://alayza-pdv-ia-insights.<subdominio>.workers.dev depois do 1º deploy.
IA_WORKER_URL = ""
