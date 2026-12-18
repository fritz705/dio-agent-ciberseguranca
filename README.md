# DIO Agent: mentor de cibersegurança

> Desafio de projeto da [DIO](https://dio.me): especializar o [DIO Agent](https://github.com/digitalinnovationone/dio-agent) como mentor de cibersegurança, rodando no harness **Hermes**.


**Autor:** Miguel Stuart · [LinkedIn](https://www.linkedin.com/in/miguel-stuart) · [GitHub](https://github.com/fritz705)

---

## A especialização e o porquê

O DIO Agent original é um mentor de estudos genérico. Eu o especializei como **mentor de cibersegurança defensiva**, com olhar de AppSec.

< -->
**Por que essa especialização:** um chat genérico, quando recebe um código com falha, costuma devolver o código corrigido na hora. Isso resolve o problema daquele momento, mas não ensina a reconhecer a falha na próxima vez. E, em segurança, a resposta certa depende do contexto: a mesma falha é um detalhe num laboratório local e um incidente grave num servidor exposto na internet.

Com a especialização, o agente:

1. **Pergunta o contexto antes** de sugerir qualquer comando: o que é o sistema, onde roda, quem acessa e que dados guarda.
2. **Explica a falha** com referências do mercado (OWASP, CWE e MITRE ATT&CK).
3. **Mede o risco** com impacto, probabilidade e severidade.
4. **Orienta a correção** e valida junto com o estudante, sem entregar tudo pronto.
5. **É defensivo:** trabalha só com sistemas próprios ou de laboratório.

Nenhum modelo foi treinado. O agente aprende pelo que está escrito nos arquivos do projeto.

---

## Arquivos criados e alterados

| Arquivo | O que é | Tipo |
|---------|---------|------|
| [`skills/vulnerability-analysis/SKILL.md`](skills/vulnerability-analysis/SKILL.md) | O roteiro que o agente segue numa análise de segurança | Criado |
| [`skills/vulnerability-analysis/README.md`](skills/vulnerability-analysis/README.md) | Explica a skill para pessoas | Criado |
| [`agent/knowledge/security-basics.md`](agent/knowledge/security-basics.md) | Vulnerabilidade, ameaça, risco, tríade CIA, matriz de severidade e boas práticas | Criado |
| [`agent/persona.md`](agent/persona.md) | Nova seção "Especialização: mentor de cibersegurança" | Alterado |
| [`AGENTS.md`](AGENTS.md) | Linha da skill na tabela, o novo arquivo de conhecimento e a regra de segurança defensiva | Alterado |
| [`lab/vulneravel/app.py`](lab/vulneravel/app.py) | Login de laboratório com injeção de SQL | Criado |
| [`lab/corrigido/app.py`](lab/corrigido/app.py) | O mesmo login com consulta parametrizada | Criado |
| [`lab/testar_login.py`](lab/testar_login.py) | Compara as duas versões com as mesmas entradas | Criado |

---

## Melhoria escolhida: saída padronizada com impacto, probabilidade e severidade

Toda análise do agente sai no mesmo formato, definido no `SKILL.md`:

```
Falha: <nome> (<CWE ou OWASP>)
Onde: <arquivo:linha ou item de configuração>
Técnica ATT&CK: <ID e nome, ou "não se aplica">
Impacto: <baixo | médio | alto> - <o que se perde, pela tríade CIA>
Probabilidade: <baixa | média | alta> - <por quê, no contexto informado>
Severidade: <baixa | média | alta | crítica> - <justificativa em uma frase>
Correção: <princípio e próximo passo>
Como validar: <teste que o estudante pode fazer>
```

A severidade sai de uma matriz de impacto × probabilidade, que está em `agent/knowledge/security-basics.md`. Assim duas análises podem ser comparadas, e o resultado vai direto para um relatório. Quando falta contexto, o agente escreve "depende de" e pergunta, em vez de chutar.

---

## Laboratório: injeção de SQL

`lab/vulneravel/app.py` monta a consulta concatenando o que o usuário digita:

```python
query = "SELECT * FROM usuarios WHERE usuario = '" + usuario + "' AND senha = '" + senha + "'"
```

Com o usuário `admin' --`, o resto da consulta vira comentário e a senha deixa de ser verificada. A versão corrigida usa consulta parametrizada, em que comando e dados vão separados:

```python
query = "SELECT 1 FROM usuarios WHERE usuario = ? AND senha = ?"
conn.execute(query, (usuario, senha))
```

Para ver a diferença, rode na raiz do projeto:

```
python lab/testar_login.py
```

Resultado:

```
== vulneravel ==
login correto      -> LIBERADO
senha errada       -> negado
entrada maliciosa  -> LIBERADO

== corrigido ==
login correto      -> LIBERADO
senha errada       -> negado
entrada maliciosa  -> negado
```

Todos os testes foram feitos só com código próprio, de laboratório, em banco de dados em memória.

---

## Como rodar o agente no Hermes

1. Instale o Hermes seguindo a [documentação oficial](https://hermes-agent.nousresearch.com/docs) e conecte um provedor de IA (`hermes model`).
2. Clone este repositório:
   ```
   git clone https://github.com/fritz705/dio-agent-ciberseguranca.git
   ```
3. **Abra o terminal dentro da pasta do projeto**, a que tem o `AGENTS.md`. Se abrir em outro lugar, o Hermes não encontra os arquivos.
   ```
   cd dio-agent-ciberseguranca
   hermes
   ```
4. Converse. Exemplos:
   - `Atue como especialista em AppSec. Analise lab/vulneravel/app.py: encontre a falha, explique a exploração, cite a técnica do MITRE ATT&CK e reescreva o código.`
   - `Corrigi o código em lab/corrigido/app.py. Analise de novo e confirme se a falha foi mitigada.`
   - `Tenho um servidor Ubuntu de laboratório exposto na internet. Como deixo ele mais seguro?`

---

## Prints

### DIO Agent carregado no Hermes

![Agente carregado](docs/prints/00-agente-carregado.png)

### Análise do `app.py` vulnerável

![Análise do app.py](docs/prints/01-analise-app.png)

### Validação da correção

![Validação da correção](docs/prints/02-validacao-correcao.png)

### Perguntas de contexto (servidor Ubuntu)

O agente começou só com comandos de leitura, que não alteram nada, e perguntou o contexto antes de montar o passo a passo: *"o que esse servidor roda (site, banco, Docker?) e quais desses serviços ficam abertos para a internet?"*

![Perguntas de contexto](docs/prints/03-perguntas-contexto.png)

### Plano de hardening depois do contexto

Com a resposta (Nginx, SSH com senha, sem Docker, laboratório), o agente montou um plano em ordem segura: primeiro comandos só de leitura, depois atualização, firewall com a regra do SSH antes de ativar, e SSH com chave.

![Hardening do servidor](docs/prints/04-hardening-servidor.png)

---

## O que aprendi

Com o curso da DIO eu aprendi a encontrar e mitigar falhas de segurança em sistemas comprometidos e também aprendi muito mais sobre o mundo da Cybersegurança e seus pontos mais importantes, adquiri uma base sólida para estudos futuros.
---

## Créditos

Projeto base: [digitalinnovationone/dio-agent](https://github.com/digitalinnovationone/dio-agent). O restante da documentação original do DIO Agent (outras skills, glossário) continua nas pastas `skills/` e `docs/`.
