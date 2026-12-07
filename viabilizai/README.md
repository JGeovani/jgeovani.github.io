# ViabilizAI — MVP 0.2

Protótipo acadêmico de Social Mobility Intelligence: landing page e demonstração de diagnóstico de barreiras por regras determinísticas. Não possui IA integrada, backend, cadastro ou persistência de dados. Não concede bolsas, não seleciona candidatos e não prevê sucesso.

## Executar
Abra `index.html` em um navegador ou execute `python -m http.server 8000` nesta pasta e acesse http://localhost:8000.

## Publicação no GitHub Pages
Site de projeto na pasta `viabilizai/` do repositório público `jgeovani/jgeovani.github.io`, branch `master`. Endereço: https://jgeovani.github.io/viabilizai/
Não publique o termo assinado, relatório acadêmico com dados pessoais ou respostas identificáveis.

## Regras
Objetivo gera uma recomendação básica; recursos financeiros, localização e rede de apoio acrescentam sugestões conforme opções escolhidas. Não há pontuação de pessoas. Alterar ou limpar campos invalida o resultado. O download TXT é gerado localmente.

## Validação de extensão
Apresente o MVP à Edugital e ao público autorizado. Registre datas, horas efetivas, número real de participantes, tarefas realizadas e opiniões anonimizadas. Indicadores sugeridos: conclusão da tarefa, clareza e utilidade (1–5), melhorias sugeridas. Não invente resultados ou feedback.

## MVP 0.2 — PEX V

Inclui laboratório de cenários e pipeline reprodutível (Python 3, biblioteca padrão). Execute `python analise/pipeline.py` para regenerar CSV e JSON. O dashboard apresenta os agregados do JSON incorporados no HTML; se a matriz mudar, atualize também os números do dashboard. A base é sintética e balanceada por construção, não representa prevalência real. Não há modelo treinado nem coleta de dados de usuários. A publicação deve incluir a pasta `analise/`. A avaliação externa depende de registro real e autorização.
