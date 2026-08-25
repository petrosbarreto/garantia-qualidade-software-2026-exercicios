Parte A — Erro, defeito e falha (25 pontos)


A1.   Erro:  O Desenvolvedor entendeu errado a API
    Defeito: Defeito tipico na linha de codigo mes = data.month - 1, a operaçao de -1 gera a falha
    falha: O sistema não relata relatorios em janeiro

A2.   Erro: O desenvolvedor esqueceu de implementar uma validação de CPF correta.
	Defeito: Não há uma validação se o tamanho do CPF é diferente de 11.
	Falha: Não descrito. Terá que ser rodada uma função que usa o CPF e gera o defeito para ser analisado.
    
A3. Erro: O desenvolvedor não implementou uma espera ao clicar em salvar.
	Defeito: Não há uma espera e não uma validação do dado registrado com as regras de negócio.
	Falha: O sistema gera dados redundantes, fugindo do resultado esperado que seria salvar apenas uma vez.
    
A4.  Erro: O desenvolvedor esqueceu de implementar a validação do campo obrigatório.
	Defeito: Ausência de validação na tela e na função de salvar no banco de dados de um campo obrigatório.
	Falha: O sistema salva registros com campos nulos onde deveriam ser obrigatórios.
	
A5.  Erro: Não descrito. Precisa ser investigado quais os possíveis casos de erros para a função.
	Defeito: Não descrito. Pode ou não haver erros que levam à falha.
	Falha: Não descrito. Terá que ser testado cada caminho possível para a função.

A6. Erro: Desenvolvedor escreveu por acidente a senha do banco de dados no código-fonte
Defeito: Dados confidenciais presentes no código estático e público
Falha: Falha em proteger dados sigilosos

A7. Erro: Desenvolvedor não levou em consideração ou não testou o sistema em um mês com 31 dias
Defeito: Cálculo da data
Falha: Multa errada por 1 dia

A8. Erro: O gerente do projeto não implementou o requisito adequado
Defeito: Código de multa faz a cobrança errada
Falha: O sistema gera uma multa que não está de acordo com a lei

a) Uma falha é quando o código, ao ser executado, entrega um resultado indesejado ou inesperado. Como o sistema pede o CPF e registra, é esperado que este CPF seja utilizado de alguma forma no requisito do sistema, porém como não foi descrito, a falha não pode ser identificada.

b) É possível que haja defeito, só há como saber se for feito um teste assertivo na função de registro. E sim, há um problema de qualidade, pois um software como esse tem uma chance de não entregar o valor desejado, do que um código testado onde o valor é garantido. Qualidade e defeitos são diferentes, porém quanto mais  defeitos, geralmente há uma menor qualidade.


### Parte B — Definições de qualidade aplicadas (20 pontos)
B1. 
	Crosby está interessado apenas na conformidade com os requisitos, então ele só está interessado se o sistema consegue entregar a multa. Ele deixa passar as regras de negócio implícitas, como por exemplo ser prático, rápido e não quebrar.

	Juran se importa com a qualidade apenas para o uso. Se nesse caso usamos o usuário como métrica, pode ser feito um bom sistema de cálculo de multas que roda rápido, porém ele deixa escapar: o que acontece se não tem mais livros? Como o gerente consegue gerenciar? Coletar dados de uso? Cada membro tem interesses diferentes no aplicativo.

	Ausência de deficiências: mesmo se o sistema funciona sem erros, isso deixa escapar as partes positivas do sistema. O sistema tem que ser rápido, acessível, escalável.

	Weinberg se preocupa com o valor para cada usuário, fazendo um sistema que entrega maior valor para todas as áreas, como usuário, gerente, funcionário. Ele deixa escapar por ser muito ambíguo: o que é qualidade para cada um?	

B2. O sistema deve calcular a multa de forma rápida e sem erros para o usuário, deve conseguir atualizar os dados da biblioteca de forma que siga os padrões ACID com um banco de dados CRUD. O administrador deve poder analisar dados de uso. E deve ser calculado conforme todas as regras de negócio.
Implícitas: Usuários devem conseguir logar apenas com seus dados, armazenar dados confidenciais de uma forma segura, avisar ao usuário quando o último dia se aproxima, uma forma de pagamento com cartão/pix que realmente funcione e valide.

B3. Aluno. Está interessado em ser avisado quando chega perto do dia final e que o pagamento não dê erro.
Administrador. Está interessado em conseguir atualizar o banco de dados.
Gerente. Está interessado em analisar a taxa de atraso, pagamento de multas, avaliação.
Funcionário. Conseguir atualizar o sistema.
Dono. Receber o pagamento e conseguir ajustar o preço de multas.

Conflito: O Dono quer conseguir aumentar o preço e fazer com que seja pago de forma estrita sem tolerância. Porém alunos querem o sistema de uma maneira flexível e não devem pagar se por exemplo não foram avisados de forma clara.

### C

C4:
	assert calcular_multa(0, 1.0) == 0.0
		essa linha testa o caso de if
			if dias_atraso <= 0:
				return 0.0
	assert calcular_multa(5, 1.0) == 5.0
		esse teste garante que a fórmula está funcionando
			return dias_atraso * valor_diario
	assert calcular_multa(-2, 1.0) == 0.0
		também testa o caso do if
			if dias_atraso <= 0:
				return 0.0
	assert calcular_multa(6, 0.5) == 3.0
		testa a fórmula
		return dias_atraso * valor_diario

C5: esses testes passaram por uma asserção? Apenas testes que cobrem tudo e não garantem que os dados estão corretos não servem para nada. E se eu mudar algo no código, eles quebram? Se não quebram, então os testes têm algo de errado.




### Parte D — QA, QC e Teste (15 pontos)

D1 QA. um trabalho preventivo 
D2 QC. Rodar o teste e a funcao do qc 
D3 QA. Ferramenta automatizada para prevencao de erros
D4 QA. Requisitos antes de comecar faz parte do trabalho de QA
D5 QA. Esta respnsavel em propor o teste ao cliente
D6 QA. O treino de equpe esta relecionado a prevencao
D7 QC - sao ferramentas para analise do codigo estatico
D8 QA- Gerenciar e estruturar o projeto e funcao de QA
D9 QA- analisar metricas e tendencias e uma funcao do profissional de qa
D10 QC- um teste sobre um artefado que ja existe
D11 QA- um padrao para a equpie, preventivo
D12 QC- Roda um teste sobre o artefato entao e qc
D13 Isso e teste de QC e nao de QA, ja que se trata de testar um codigo estatico

a) Essa área está responsável por gerenciar, analisar, padronizar e prevenir erros. Sendo feito de diversas maneiras como orientar o time em quais tecnologias utilizar, fazer análise sobre os requisitos, tomar decisões importantes.

b) 1. O time vai consertar erros mas vão aparecer outros, pois não há uma visão do projeto.
2. Desenvolvedores entrarão em conflito em qual solução utilizar.

c) Contratar 1 profissional de QA para gerenciar o projeto de verdade, e 4 profissionais de QC para realmente executarem o teste e gerar relatórios.elatorios

### Parte E — Análise de caso com parecer (10 pontos)

## E1 
Utilizo um critério dividido em 3 com base na sua prioridade:
1. Risco Jurídico/segurança para o cliente/Falha de funcionamento, alta prioridade: Evitar qualquer violação de lei e minimizar algum dado confidencial do paciente, por se tratar de um aplicativo de saúde teremos muitos dados confidenciais e se forem expostos poderá criar um risco a longo prazo como uma multa ou uma percepção ruim do aplicativo, fazendo com que seja impossível de se recuperar.
2. Confiabilidade e impacto negativo para o cliente, média prioridade: Garantir que o cliente consiga utilizar o aplicativo para fazer suas operações de consultas e agendamentos de uma forma rápida que gere valor para ele.
3. Gestão Interna, baixa prioridade: Garantir que gerentes consigam consultar e fazer análises no uso do aplicativo. Com base nisso eu ordenei:

- P2. Risco jurídico extremo, pode ser explorado por pessoas má-intencionadas para conseguir dados confidenciais e gerar processos.
- P5. O módulo de agendamento é uma função crítica para o cliente, se houver algum erro fará o aplicativo ser inutilizado.
- P1. A duplicação em consulta é uma falha de média prioridade pois indica uma falha na confiabilidade do sistema em gerar apenas 1 consulta por cliente, além da demora e gerar frustrações. 
- P3. Um problema de acessibilidade é impactante mas é apenas para um percentual menor de usuários, por isso a menor prioridade.
- P4. Problema de gestão tem a menor prioridade.

## E2 

- P1. Paciente. Pois terá que ser corrigido o erro pela equipe e corrigir todas as consultas erradas.
- P2. Órgão de controle. É um risco de segurança que abrange a sociedade como um todo.
- P3. Sociedade. Um problema de acessibilidade que afeta uma minoria da sociedade.
- P4. Gestor da rede. Dificulta fazer a gestão do uso no aplicativo.
- P5. Equipe de desenvolvimento. Terá que ser implementado testes.

## E3
Não liberar. Com esse erro crítico de segurança e o módulo principal sendo o sistema de agendamento que não foi testado, esse aplicativo não está pronto para ir ao ar. Isso afeta toda a instituição, podendo haver falhas muito mais críticas e muito mais riscos de segurança no módulo de agendamento que nunca foi testado. E falhas nesse módulo podem gerar frustrações onde os clientes vão gerar críticas negativas e nunca mais utilizar o app. Consertar a falha P2 é de maior prioridade e após isso fazer testes que abrangem uma grande cobertura no sistema de agendamento para consertar a falha P5 que afeta os desenvolvedores. Após isso a falha P1 que afeta o cliente deve ser corrigida para não gerar frustrações e críticas negativas. Uma análise de usuário também deve ser feita para saber se a falha P3 abrange uma quantidade significativa de usuários.



### F 

professor nao liberou o codio :(