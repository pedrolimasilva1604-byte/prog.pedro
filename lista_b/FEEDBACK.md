# Feedback da Lista B

Fala, Pedro.

Vi seu comentário no bubble_sort dizendo que a IA falou pra usar uma variável de controle. A IA tem razão, a ideia é boa.

Pensa assim: você passa a lista inteira comparando os vizinhos. Se numa passada inteira você não trocou ninguém de lugar, a lista já está em ordem e não precisa continuar. A variável `trocou` serve pra avisar isso. Começa a passada com `trocou = False`, e só vira `True` quando você realmente troca dois números. Se a passada terminou e ela continua `False`, pode parar.

No seu código o `trocou = True` ficou fora do `if`, então vira True toda vez que você compara, mesmo sem trocar. Aí ela nunca avisa nada. É só mover pra dentro do `if`, junto da troca.

Outra coisa: na mesma linha do `trocou = False` você colou um texto entre aspas triplas. Isso trava o Python, o arquivo nem abre e nenhum teste roda. Se quer deixar um comentário, usa `#` numa linha separada.

Mais três coisas pra olhar: `passagem_bubble` era uma passada só e a sua ordena a lista toda. As funções de ordenação mexem na lista original, e o enunciado pede pra trabalhar numa cópia. E o `par_que_soma` devolve os números, mas era pra devolver as posições deles na lista.

Você é um ótimo aluno, e esses detalhes são coisa pequena perto do que você já mostrou que sabe fazer. Continua estudando e praticando desse jeito, porque você tem um futuro brilhante nessa área.

Prof. Diego
