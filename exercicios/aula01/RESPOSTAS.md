### Parte A ###

A1 | A pessoa entender que o mês começa em 0 é um erro humano. | mes = data.month-1 é o defeito no código. | O relatório do mês de janeiro sair vazio é a falha, pois retorna um comportamento inesperado do sistema.

A2 | O erro não está descrito, é necessário investigar para saber se há algum requisito errado ou se o desenvolvedor errou. | O defeito está na lógica da validação, o CPF deveria permitir obrigatoriamente 11 dígitos, não aceitar 10. | A falha é o CPF poder ser processado com apenas 10 dígitos, é esperado de um CPF possuir 11 dígitos, portanto, possuir apenas 10 dígitos é considerado falha, mesmo que nenhum cliente reclame.

A3 | O erro não está descrito, é necessário investigar o por que não foi considerado a possibilidade de cliques duplicados. | O defeito está no sistema que permite novos empréstimos após o primeiro clique. | A falha é o sistema registrando dois empréstimos, o esperado seria registrar apenas 1.

A4 | O erro humano é o desenvolvedor não ter cumprido com o requisito. | O sistema deveria ter alguma validação para identificar se um campo está nulo ou não. | 4000 registros vazios no banco é uma falha, não era esperado ter registros nulos no banco.

A5 | Não descrito, é necessário investigar o por que da função ser tão complexa. | Não descrito, não é possível saber se há algum defeito, seria necessário realizar testes. | Não descrito, como nunca deu problema, o resultado sempre foi esperado, portanto, não há falhas aparentes.

A6 | O erro humano é a decisão ou desatenção de publicar uma credencial sensível em um repositório público. | O defeito é a senha do banco está direto no texto quando foi publicado. | Não está descrito se há falhas, o sistema não vazou nenhum dado por si, uma falha necessariamente precisa ser um resultado inesperado do sistema.

A7 | Não está descrito, seria necessário investigar se o erro humano foi do desenvolvedor ou da biblioteca em si. | Não está descrito qual é o defeito, ele pode ser na lógica do cálculo ou uma atualização na biblioteca que quebrou algo no sistema. | Ao errar o cálculo da multa nos meses que possuem 31 dias, o sistema retorna um comportamento não esperado, uma falha.

A8 | O erro humano é a aprovação de uma regra que é contrária a lei. | O defeito é a lógica da regra seguir o requisito contrário a lei. | Apesar do sistema retornar um resultado tecnicamente esperado, não é esperado que o sistema descumpra a lei, portanto há uma falha sim.

### A
Defeitos são inconsistências no código de um software causados por um erro. Todavia, não é possível dizer que há um defeito já que não foram performados testes suficientes, um defeito pode existir em uma função e aparecer apenas em uma circunstância muito especifica, podendo levar anos para acontecer, testes poderiam identificar um possível defeito.

Qualidade de software é o grau em que o sistema satisfaz as necessidades declaradas e implícitas de suas diversas partes interessadas, produzindo assim valor. Considerando a definição de qualidade trabalhada em sala, um problema de qualidade é quando um sistema não se comporta da maneira esperada ou possuí problemas implícitos como funções altamente complexas e manutenção de alto risco. Uma função com 31 em complexidade é altamente complexa e possui um risco extremamente alto de manutenção, sendo necessário na maioria das vezes, refatoração.
Defeito pode ser considerado um problema de qualidade, mas problemas de qualidade como citados acima, englobam outros fatores.

### B
No A8, o defeito está no requisito, pois o código apenas executou as instruções escritas, o requisito deveria ter sido validado conforme a lei. O erro humano que validou uma regra ilegal, gerou um defeito. Essa situação demonstra que testes devem ir além de apenas testar o código, mas também validar requisitos.



### Parte B ###

O sistema deve calcular a multa por atraso na devolução

### B1

A definição de Crosby diz que qualidade é a conformidade com os requisitos, portanto, o programa teria qualidade se a lógica do cálculo foi implementada já que segue aos requisitos. Todavia, a definição de Crosby deixa escapar nesse caso, pois o requisito é bem vago e qualquer lógica de cálculo estaria em conformidade.

A definição de Juran diz que a qualidade é a adequação ao uso, portanto, o sistema terá qualidade se o cálculo atender as necessidades da biblioteca. No entanto, um sistema pode ser adequado ao uso mesmo apresentando vários problemas internos, como falhas na segurança.

A qualidade ser ausência de defeitos ilumina a parte técnica do sistema, tentando ao máximo eliminar a quantidade de defeitos. No entanto, ele deixa escapar na parte de requisitos, não adianta um sistema sem defeitos que não cumpre o que lhe é pedido.

A definição de Weinberg diz que qualidade é valor para alguma pessoa, essa definição diz que a qualidade é relativa para cada parte do sistema. Entretanto, existe um problema que é justamente definir o que é valor em cada parte.

### B2

O sistema deve calcular a multa por atraso multiplicando o número de dias de atraso pelo valor de 2,00R$ ao dia. A contagem de dias de atraso deve começar as 00h00 do dia seguinte à data de devolução prevista e deve excluir dias de não funcionamento da biblioteca, o valor total da multa nunca poderá ultrapassar o limite de 50,00R$ por item. A data de devolução será sempre 7 dias após o empréstimo, não podendo realizar empréstimos no domingo ou feriados.

Necessidades implícitas do sistema: O sistema não poderá contar multa os dias de não funcionamento, por exemplo, um feriado em que esteja fechada. Caso o usuário não tenha atrasado, não será cobrada multa. Caso o dia de devolução seja um dia de não funcionamento, o usuário poderá devolver sem pagar multa no próximo dia de funcionamento. A regra da multa deve ser seguindo a seguinte fórmula: multa = min(2.diasPassados, 50), não podendo ultrapassar 50 reais. Os dias de funcionamento são de segunda à sábado, não funcionando em feriados ou domingo, funcionando normalmente em feriados facultativos.

### B3
As partes interessadas nos requisitos são: O usuário, que consideraria a multa calculada com qualidade se a multa for calculada corretamente e sem cobranças indevidas.

O bibliotecário consideraria a qualidade do cálculo da multa devido a sua automação, dessa maneira não iria ser necessário realizar cálculos manualmente.

A direção consideraria de qualidade uma multa que siga a política da instituição e se incentivasse o usuário a devolver os livros no prazo.

O setor financeiro iria considerar de qualidade uma multa com valores corretos e registrados de maneira confiável para ter um controle financeiro.

A equipe de desenvolvimento iria considerar a qualidade de uma multa sendo ela clara, objetiva e verificável, permitindo implementar e testar o cálculo sem dúvidas.

Um conflito de interesses pode existir entre o usuário e a direção, o usuário pode considerar 2,00R$ ao dia multo alto para uma cobrança, enquanto a direção pode considerar esse valor adequado para incentivar a devolução dos livros na data prevista.



### Parte C ###


### C5

Caso 01 | Entrada 0 dias de atraso e valor diário 1.0 | Esperado 0.0 | Testa se o programa retorna 0 caso não tenha atrasos.

Caso 02 | Entrada -3 dias de atraso e valor diário 1.0 | Esperado 0.0 | Testa se está funcionando a regra para valores abaixo de zero.

Caso 03 | Entrada 5 dias de atraso e valor diário 2.0 | Esperado 10.0 | Testa o cálculo normal da multa, esse caso poderia se aplicar a outros números inteiros também.

Caso 04 | Entrada 3 dias de atraso e valor diário 2.5 | Esperado 7.5 | Testa se a função consegue suportar e retornar valores decimais.

Reflexão obrigatória:

Como gestor, caso observasse uma cover de 100% no terminal, eu faria a seguinte pergunta: "Foi realizado algum teste de asserção? Como posso saber se os dados estão sendo processados e retornados como esperado?".

### Parte D ###

D1 | QA | Considerado QA pois é uma prática obrigatória no processo de desenvolvimento para prevenção de 
problemas.

D2 | Teste | Testes pois Pytest executa testes automatizados para detectar possíveis bugs ou defeitos.

D3 | QA | QA pois define que a equipe vai usar uma prática de desenvolvimento durante a criação.

D4 | QA | Validação de requisitos fazem parte de QA.

D5 | Teste | Testes de aceitação entram em testes pois são a última etapa para conseguir a validação de um cliente.

D6 | QA | QA também lida com capacitação das equipes.

D7 | QC | Ruff e mypy são ferramentas que analisam o código em busca de problemas, se enquadra em QC e não Testes pois não verificam o comportamento do código.

D8 | QA | Escolher o ciclo de vida se enquadra em processo, em que QA é o responsável.

D9 | QC | Analisar defeitos encontrados no produto se enquadra em QC pois QC trabalha no produto em si para encontrar defeitos que já ocorreram.

D10 | Teste | Testes exploratórios são técnicas de testes.

D11 | QA | Define um padrão de processo, se encaixando em QA.

D12 | Teste | Verificar o comportamento de uma aplicação entra em testes.

D13 | QC | Se enquadra em QC pois a equipe recebeu um sistema para realizar
os testes manuais, e não o processo.

### A

Seria QC, pois QC é focado no sistema entregue para encontrar defeitos através de testes e execuções. Já QA é focado no desenvolvimento e requisitos para detectar erros antes da produção.

### B

A equipe vai ser consequentemente sobrecarregada dependendo da quantidade de defeitos que aparecerem, a entrega pode ser atrasada ou entregue com falhas.
Por não possuir uma definição clara entre QA e QC, o time pode acabar detectando muitos problemas que poderiam ter sido identificados na produção.

### C

Transferir alguém do time assumir o papel de QA, atuando na produção dos sistemas.



### Parte E ###

Utilizando um critério para ordenar de: impacto, abrangência, legalidade jurídica e financeiro, como
estamos lidando com um sistema de saúde, todos os critérios são de alto risco, sendo necessário avaliar primeiramente o impacto do problema, depois quantas pessoas serão afetadas, se esse problema afeta a legislação brasileira e qual o custo do problema. A ordem abaixo ficou dessa maneira:

P2 | Expor dados pessoais de usuários é uma violação muito grave, podendo acarretar processos e impactar a privacidade das pessoas afetadas.

P3 | Impossibilita pacientes com necessidades especiais de conseguirem agendar uma consulta.

P5 | Complexidade 40 sem nenhum teste pode ser extremamente instável, não sendo possível saber se existe algum defeito, o tamanho do impacto e abrangência dele, o que pode ser extremamente arriscado, pois pode até mesmo derrubar o sistema.

P1 | Duplicar a consulta pode causar problemas na organização, vagas e dificuldades no atendimento.

P4 | Um relatório que gera dados incorretos pode prejudicar tomadas de decisão.

### E1

Na P1, temos o paciente, o profissional de saúde, gestor de rede e sociedade. Na P2 temos o paciente, órgão de controle, sociedade e gestor de rede. Na P3 é o paciente, sociedade e gestor de rede. Na P4 é o gestor de rede, órgão de controle e sociedade. Por fim, na P5 a parte prejudicada é a equipe de desenvolvimento e o gestor de rede.

### E2

Não recomendo liberar, há problemas graves no sistema incluindo problemas que limitam e impossibilitam pessoas que necessitam de agendamento urgente. Em um sistema de saúde cada erro ou agendamento não feito pode acabar indiretamente custando a saúde de um paciente, além de exposição de dados pessoais de pacientes sem permissão, mesmo que por um segundo, configura uma violação à Lei Geral de Proteção de Dados, sendo muito mais grave por se tratar de um sistema de saúde. O sistema ainda possui uma instabilidade que não pode ser medida devido à falta de testes, não há sentido em liberar, a solução seria adiar a liberação para corrigir os problemas e refatorar o módulo.

### E3

A P2 é mais grave que a P1 devido aos critérios usados. Apesar de ocorrer por apenas 1 segundo, abrange várias pessoas e viola a privacidade delas, o que pode causar problemas jurídicos, setores como desenvolvedores, gestores, responsáveis pela parte jurídica e possivelmente alguns pacientes, podem priorizar a P2.
Todavia, o ponto de vista pode mudar de acordo com a parte interessada, um paciente ou profissional de saúde pode acabar considerando a P1 mais grave devido ao impacto no atendimento.



### Parte F ###

Parte F não pode ser realizada, o exercicio pede para auditar um sistema de biblioteca no github, mas ao clicar no link mostra erro 404.