# SKY JUMPER

Um jogo de plataforma desenvolvido com Pygame Zero.

## Sobre o Projeto

Desenvolvi esse projeto para um teste para vaga de instrutor na plataforma Kodland. O maior desafio foi, com pouca experiência, desenvolver um código enxuto e que atendesse a todas as exigências pedidas no teste! Me ajudou bastante a aplicar técnicas de clean code e otimizar a estrutura.

## Como Jogar

- **Setas direcionais**: Movimentar o personagem
- **Espaço**: Pular
- **Mouse**: Interagir com os botões do menu

## Objetivo

Sobreviva o máximo de tempo possível desviando dos inimigos! Você tem 3 vidas. Cada colisão com um inimigo remove uma vida. Cair do mapa termina o jogo instantaneamente.

## Instalação

1. Certifique-se de ter Python 3 instalado
2. Instale a biblioteca Pygame Zero:
```bash
pip install pgzero
```

## Executar o Jogo

```bash
python3 main.py
```

## Estrutura do Código

O projeto está organizado em 3 arquivos principais:

- **config.py** (11 linhas): Constantes do jogo
- **entities.py** (64 linhas): Classes Player e Enemy com sistema de animação
- **main.py** (133 linhas): Lógica principal, menu e estados do jogo

**Total: 208 linhas de código**

## Recursos

- Sistema de menu com opções de iniciar, toggle de som e sair
- Música de fundo e efeitos sonoros
- Sistema de animação sprite baseado em frames
- Múltiplos inimigos com IA de patrulha
- Sistema de vidas e invulnerabilidade temporária
- Estados do jogo (menu, jogando, game over)

## Tecnologias

- Python 3
- Pygame Zero (pgzrun)
- Bibliotecas usadas: math, random, pygame.Rect
