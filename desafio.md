Projeto A — Jogo de adivinhação

Objetivo: construir sozinho, consultando a documentação oficial do Python, um jogo de terminal em que o programa sorteia um número secreto e guia o jogador até acertar ou esgotar as tentativas. O alvo real não é o joguinho: é provar que você consegue ler a documentação e montar um programa completo sem depender de código pronto.

Onde se encaixa — Python

- Dados (principal): tratar, cruzar e analisar dados; base das bibliotecas de IA/ML.
- Desenvolvimento (amplamente): construir aplicações, scripts e APIs.
- DevOps (amplamente): automatizar tarefas, builds e ferramentas de entrega.

O jogo pronto precisa fazer isso

- Sortear um número inteiro de 1 a 100 sem mostrá-lo.
- Dar ao jogador até 7 tentativas.
- A cada tentativa, ler o palpite e responder de forma clara se o número secreto é maior ou menor que o palpite.
- Se o jogador acertar, avisar que venceu e informar em quantas tentativas.
- Se as 7 tentativas acabarem, revelar o número secreto e avisar que perdeu.
- No final, perguntar se o jogador quer jogar de novo. Se quiser, começa outra partida com novo número e contador zerado; se não, encerra o programa.
- Nunca mostrar o número secreto antes da hora.

O que eu quero que você atinja com isso

- Ler a documentação e descobrir como receber o que a pessoa digita, converter texto em número, sortear um número, repetir ações, comparar valores e controlar um contador.
- Perceber o que você já sabe de JavaScript e o que só mudou de sintaxe em Python.
- Conseguir explicar com suas palavras o que cada parte do programa faz, sem decorar código.
- Criar o hábito de ler a mensagem de erro, testar uma hipótese e só depois pedir ajuda.

Critérios de pronto

- [ ] Uma partida em que você acerta antes de esgotar as tentativas mostra a vitória e o contador correto.
- [ ] Uma partida em que você erra todas as 7 tentativas revela o número secreto e mostra a derrota.
- [ ] Escolher jogar de novo inicia outra partida, com novo número e contador zerado.
- [ ] Escolher sair encerra o programa.
- [ ] O número secreto nunca aparece antes do final da partida.

Fora do escopo por enquanto: interface visual, placar salvo em arquivo, bibliotecas externas e validar entradas inválidas (texto ou número fora de 1 a 100). Isso fica para uma versão 2, se você quiser.

Fatias sugeridas

1. Fazer o sorteio funcionar e mostrar o número na tela só para testar — 10 min.
2. Ler um palpite e responder “maior” ou “menor” — 15 a 20 min.
3. Completar a partida: 7 tentativas, contador e mensagem de vitória ou derrota — 20 a 30 min.
4. Permitir jogar de novo sem reiniciar o programa — 10 a 15 min.
5. Opcional: tratar entradas inválidas sem derrubar o jogo.

Próximo passo: hoje, faça só a fatia 1, em 10 a 15 minutos: o programa deve sortear um número de 1 a 100 e mostrá-lo na tela. Nada além disso. Quando funcionar, me conte o que você pesquisou na documentação e o que achou estranho — e lembre-se: se quiser dica ou resposta, é só pedir.
