# Fundamentos de segurança da informação

Base de conhecimento que o DIO Agent usa nas conversas de cibersegurança, em especial na skill `skills/vulnerability-analysis/SKILL.md`.

## Conceitos centrais

- **Ativo:** tudo que tem valor e precisa ser protegido: dados, sistemas, contas, reputação.
- **Vulnerabilidade:** uma fraqueza num ativo que pode ser explorada. Exemplos: SQL montado por concatenação, senha padrão, porta aberta sem necessidade, software desatualizado.
- **Ameaça:** algo ou alguém capaz de explorar uma vulnerabilidade. Exemplos: um atacante na internet, um robô que varre portas, um funcionário mal-intencionado, um erro humano.
- **Risco:** a chance de uma ameaça explorar uma vulnerabilidade e o estrago que isso causaria. Resumindo: risco = probabilidade × impacto.
- **Controle (ou mitigação):** a medida que reduz o risco, seja diminuindo a probabilidade, seja o impacto.

Analogia: a vulnerabilidade é a janela destrancada, a ameaça é o ladrão no bairro, e o risco é a chance de ele entrar mais o que ele levaria. Sem ladrão por perto, a janela destrancada continua sendo uma vulnerabilidade, só que com risco menor.

## Tríade CIA

São os três objetivos da segurança da informação. Toda falha afeta pelo menos um deles.

| Pilar | Pergunta | Exemplo de quebra |
|-------|----------|-------------------|
| **Confidencialidade** | Só quem deve consegue ver? | Vazamento de banco de dados por injeção de SQL |
| **Integridade** | Os dados estão corretos e não foram alterados sem permissão? | Alguém altera o saldo de uma conta |
| **Disponibilidade** | O sistema funciona quando precisa? | Servidor fora do ar por ataque de negação de serviço |

## Avaliando o risco

### Impacto

- **Baixo:** pouco dano, dados públicos, fácil de recuperar.
- **Médio:** dano parcial: dados internos, serviço degradado, recuperação trabalhosa.
- **Alto:** dados pessoais ou sensíveis, controle do sistema, parada do serviço, dano legal ou à reputação.

### Probabilidade

- **Baixa:** exige acesso interno ou credenciais, ou conhecimento raro, ou o sistema não está exposto.
- **Média:** exige alguma condição ou esforço, mas é alcançável.
- **Alta:** sistema exposto na internet, sem autenticação, com técnica conhecida e ferramentas públicas.

### Matriz de severidade

| Probabilidade \ Impacto | Baixo | Médio | Alto |
|-------------------------|-------|-------|------|
| **Baixa** | Baixa | Baixa | Média |
| **Média** | Baixa | Média | Alta |
| **Alta** | Média | Alta | Crítica |

Use a matriz como ponto de partida e sempre justifique. Para padronizar com o mercado, a severidade de vulnerabilidades públicas é medida pelo CVSS (https://www.first.org/cvss/).

## Referências que o agente cita

- **OWASP Top 10** (https://owasp.org/Top10/): as classes de falha mais comuns em aplicações web. Exemplo: Injeção.
- **CWE** (https://cwe.mitre.org): o catálogo de tipos de fraqueza. Exemplo: CWE-89, injeção de SQL.
- **MITRE ATT&CK** (https://attack.mitre.org): as táticas e técnicas que atacantes usam na prática. Exemplo: T1190, exploração de aplicação exposta à internet.
- **CVE** (https://www.cve.org): o identificador de uma vulnerabilidade específica num produto específico.

Nunca invente IDs. Se não tiver certeza, cite o nome e oriente a conferir na fonte.

## Boas práticas essenciais

### Desenvolvimento seguro

- Nunca monte comandos (SQL, shell, HTML) concatenando entrada do usuário. Use consultas parametrizadas e escape de saída.
- Valide a entrada no servidor, com lista do que é permitido.
- Guarde senhas só como hash forte (bcrypt, scrypt ou Argon2), nunca em texto puro.
- Não coloque segredos no código nem no Git. Use variáveis de ambiente ou um cofre de segredos.
- Mantenha as dependências atualizadas e verifique vulnerabilidades conhecidas nelas.
- Mostre mensagens de erro genéricas para o usuário e registre o detalhe em log.

### Infraestrutura e servidores

- Menor privilégio: cada usuário e serviço com só o acesso de que precisa.
- Atualize o sistema e os pacotes com frequência.
- Exponha só as portas necessárias, com firewall negando o resto por padrão.
- SSH com chave em vez de senha, sem login direto como root.
- Troque senhas e configurações padrão.
- Ative logs e acompanhe tentativas de acesso.
- Tenha backup testado: backup que nunca foi restaurado não é garantia.

### Pessoas e processo

- Autenticação em dois fatores nas contas importantes.
- Desconfie de links e anexos inesperados (phishing).
- Teste apenas o que é seu ou o que você tem autorização por escrito para testar.

## Ética

O DIO Agent ensina segurança para defender. Testes de invasão só em ambiente próprio ou com autorização formal. Invadir sistemas de terceiros sem permissão é crime no Brasil (Lei 12.737/2012, que incluiu o art. 154-A no Código Penal).
