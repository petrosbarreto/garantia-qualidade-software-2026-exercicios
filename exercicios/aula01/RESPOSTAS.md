UC: Garantia da Qualidade de Software — UNIFG 2026/2
UA 1 — Fundamentos da Qualidade de Software
Entrega: [Aula 01] Andressa Carla da Silva

Parte A

A1
Situação: A pessoa entendeu que "mês" começa em 0, como em algumas APIs,
e escreveu mes = data.month - 1. Relatórios de janeiro saem vazios.
Erro: a pessoa interpretou incorretamente a representação do mês.
Defeito: a instrução mes = data.month - 1 introduziu um deslocamento
incorreto no cálculo do mês.
Falha: os relatórios referentes a janeiro são gerados vazios.
Nesse caso houve uma interpretação humana equivocada, essa interpretação
deixou uma marca no código e o código foi executado, produzindo um
resultado incorreto.

A2
Situação: O sistema aceita CPF com 10 dígitos. Nenhum usuário reclamou.
Erro: não descrito.
Defeito: o sistema permite a entrada de um CPF com quantidade incorreta
de dígitos, contrariando a regra esperada para o formato do CPF.
Falha: não descrita. Seria necessário investigar se esse CPF inválido
chega a ser utilizado em alguma operação que produza comportamento
incorreto.
O fato de nenhum usuário ter reclamado não significa que não existe
um problema. Apenas que ele não foi descoberto.

A3
Situação: Clicar duas vezes rapidamente em "Salvar" registra o
empréstimo em duplicidade.
Erro: não descrito.
Defeito: existe um problema na implementação do processo de salvamento
que permite que duas solicitações referentes ao mesmo empréstimo sejam
processadas como operações independentes.
Falha: um único empréstimo é registrado duas vezes quando o usuário
clica rapidamente duas vezes em "Salvar".
A falha está descrita, mas a localização exata do defeito exigiria
investigação do código e da interface.

A4
Situação: O requisito dizia "campo obrigatório". A tela permite salvar
vazio. O banco tem 4.000 registros nulos.
Erro: não descrito. Seria necessário investigar por que o requisito
não foi corretamente transformado em uma regra de validação durante o
desenvolvimento.
Defeito: a tela permite salvar o campo vazio, contrariando o requisito
de obrigatoriedade.
Falha: existem 4.000 registros nulos no banco de dados.
O defeito de validação foi executado e teve consequência observável
nos dados persistidos.

A5
Situação: Uma função tem complexidade ciclomática 31 e nenhum teste.
Nunca deu problema em produção.
Erro: não descrito.
Defeito: não é possível afirmar, apenas com essas informações, que
existe um defeito funcional. 
Falha: não descrita. O enunciado informa que nunca houve problema
em produção.
Portanto, não há evidência suficiente para afirmar a existência de
uma falha funcional.

A6
Situação: A senha do banco de dados está escrita no código-fonte,
que está num repositório público.
Erro: colocar uma informação sensível diretamente no código-fonte
e disponibilizar ele em um repositório público.
Defeito: a senha do banco está incorporada ao código-fonte e exposta
publicamente.
Falha: não descrita.
Existe um defeito de segurança mesmo sem uma falha observada. O uso
inadequado da credencial seria necessária para caracterizar uma falha
no sentido de comportamento observado.

A7
Situação: Ao migrar para a versão nova da biblioteca de datas,
o cálculo de multa passou a errar em 1 dia nos meses de 31 dias.
Erro: não descrito. 
Defeito: a implementação do cálculo de datas apresenta comportamento
incorreto após a migração da biblioteca.
Falha: o cálculo da multa passa a apresentar erro de um dia nos meses
de 31 dias.
Nesse caso, a falha é observável e está diretamente relacionada ao
comportamento incorreto introduzido na implementação que talvez
tenha padronizando os meses em 30 dias.

A8
Situação: O sistema funciona perfeitamente, mas o requisito estava
errado: a regra de multa aprovada pela diretoria não é a que a lei
exige.
Erro: a organização aprovou ou definiu uma regra que não corresponde
à exigência legal.
Defeito: o requisito contém uma regra incorreta em relação à legislação.
Falha: não descrita. 
Esse caso demonstra que um software pode funcionar corretamente em
relação ao requisito especificado e, ainda assim, estar inadequado
em relação ao mundo real.

A9 Bônus
(a) A5 defeito e problema de qualidade
No A5, não dá para dizer que existe um defeito só porque a função
tem complexidade ciclomática 31 e não possui testes. Essas informações
mostram que existe um risco e uma dificuldade maior para entender,
testar e manter essa função, mas não provam que ela esteja funcionando
de forma errada.
Por isso, existe um problema de qualidade, principalmente relacionado
à manutenção e à testabilidade, mas não necessariamente um defeito
funcional. Defeito e problema de qualidade não são exatamente a
mesma coisa: um defeito está ligado a algo que não está de acordo
com o que deveria funcionar, enquanto um problema de qualidade pode
envolver também dificuldade de manutenção, testes e evolução do sistema.

(b) A8 onde está o defeito?
No A8, o defeito está no requisito, e não no código. O sistema
está funcionando de acordo com o que foi pedido, mas o problema
é que o que foi pedido está errado, porque não segue a lei.
Isso também mostra uma limitação dos testes: eles conseguem verificar
se o sistema está fazendo o que foi definido, mas não garantem que
aquilo que foi definido esteja correto. Então, se o requisito estiver
errado, o sistema pode passar nos testes e ainda assim estar errado.

Parte B 
Requisito original:
"O sistema deve calcular a multa por atraso na devolução."

B1 

A definição de Crosby permite verificar se o sistema está de acordo
com aquilo que foi especificado. Neste caso, ela leva à pergunta sobre
o sistema realmente calcular a multa quando ocorre um atraso.
Mas o requisito é muito vago. Ele não define qual fórmula deve ser
utilizada, qual o valor da multa, como o atraso deve ser medido, etc.
Então, mesmo que o sistema esteja em conformidade com o requisito,
ainda não sabemos se ele representa bem a necessidade do negócio.

A definição de Juran permite analisar se o cálculo produzido pelo
sistema é adequado para a finalidade para a qual será utilizado.
No caso da biblioteca, interessa saber se o valor calculado realmente
atende às necessidades de usuários, bibliotecários e da instituição.
Mas novamente, o requisito não informa quais regras devem ser usadas
para que a multa seja considerada adequada.

A perspectiva de ausência de deficiências é sobre a ausência de
comportamentos incorretos no sistema. Por exemplo, uma multa não
deveria ser calculada de forma incorreta ou apresentar valores
inconsistentes. Porém, ausência de defeitos aparentes não garante
que a regra escolhida seja a regra correta para o negócio. Um sistema
pode calcular consistentemente uma fórmula errada.
A perspectiva de Wenberg evidencia que qualidade está relacionada ao
valor percebido pelas partes interessadas. Para um usuário, uma multa
calculada com qualidade deve ser correta e transparente, já para a
instituição, deve seguir suas regras e necessidades administrativas.
O problema é que diferentes partes interessadas podem possuir
expectativas diferentes. Por isso, é necessário transformar essas
expectativas em critérios objetivos e verificáveis.

Conclusão
As quatro perspectivas mostram pontos diferentes sobre qualidade,
mas o requisito original não é suficiente porque não explica como
a multa deve ser calculada. Para conseguir implementar e testar o
sistema corretamente, é preciso deixar as regras mais claras e
definir o que será considerado um resultado correto.

B2 

Rescrevi: "Ao registrar a devolução de um livro, o sistema deve
calcular a multa multiplicando o número de dias de atraso pelo
valor de R$ 2,00 por dia. Se o livro for devolvido até a data
prevista, a multa deve ser R$ 0,00. O resultado deve ser mostrado
com duas casas decimais."

Dessa forma, já é possível criar testes sem precisar perguntar
qual regra deve ser usada para calcular a multa.

Necessidades pensadas:

O que é considerado atraso.
Que o atraso é contado em dias.
O valor da multa por dia.
A moeda usada no cálculo.
O que acontece quando não há atraso.
A fórmula usada para calcular a multa.
Como o resultado deve ser apresentado.

B3 Partes interessadas

Usuário/aluno: Para ele, uma multa calculada com qualidade significa
pagar o valor correto, sem cobranças erradas.

Bibliotecário: Espera que o sistema faça o cálculo corretamente
e evite a necessidade de ficar corrigindo as multas manualmente.

Gestor da biblioteca: Espera que a regra seja aplicada da mesma
forma para todos os usuários e que os valores sejam confiáveis.

Setor financeiro: Precisa que os valores das multas estejam corretos
para que os registros financeiros também fiquem certos.

Equipe de dev e manutenção: Precisa que a regra seja clara
e fácil de entender, testar e alterar caso seja necessário.

E um possível conflito seria entre o usuário e o gestor da biblioteca.
O usuário pode querer pagar uma multa menor ou contestar uma cobrança,
enquanto o gestor precisa garantir que a regra definida pela biblioteca
seja aplicada corretamente.

Declaração de uso de IA: Utilizei IA como ferramenta de apoio para compreender melhor os conceitos, revisar minhas respostas e também para receber orientação sobre como utilizar o GitHub e organizar a entrega. Todo o conteúdo que estou entregando foi também revisado por mim e procurei compreender as todas as respostas antes de incluí-las na entrega. As questões que envolvem programação não foram realizadas, pois ainda não tenho conhecimento suficiente nessa area.

