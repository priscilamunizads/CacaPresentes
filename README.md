## 🎅 Caça Presentes com Papai Noel (Demo 2D)

Demo de jogo 2D desenvolvida em **Python**. No jogo, você controla o **Papai Noel** em um cenário festivo para coletar presentes antes que o tempo acabe ou que obstáculos/ameaças encerrem a rodada.


## 🎮 Sobre a Demo

Esta versão demo foi construída com foco na mecânica central de um jogo jogável em interface gráfica 2D (sem execução via console/CMD), contemplando:

* **Controle do jogador:** movimentação e ações do Papai Noel pelo cenário 2D.
* **Desafio:** coleta de presentes evitando obstáculos/armadilhas ou gerenciando o tempo/risco da fase.
* **Condição de vitória:** coletar a meta de presentes exigida antes de sofrer derrota.
* **Condição de derrota:** colidir com obstáculos/perigos, zerar vidas/energia ou esgotar o tempo limite.
* **Menu inicial:** tela de abertura com acesso ao jogo e exibição clara dos comandos de controle na própria interface.


## 🕹️ Comandos de Controle

Os comandos também ficam visíveis na tela de menu do jogo:

* **Setas direcionais (`←` `↑` `↓` `→`) ou `WASD`:** mover o Papai Noel pelo cenário
* **Barra de espaço (`Space`):** *(ajuste conforme a mecânica do seu jogo, ex.: saltar / disparar / interagir)*
* **`Enter` / clique:** iniciar ou confirmar no menu
* **`Esc` / `P`:** pausar ou retornar ao menu *(se implementado)*

---

## 📁 Estrutura de Pastas e Caminhos (`Assets`)

Para evitar problemas de carregamento de imagens e sons em outras máquinas ou após a compilação, o projeto utiliza **caminhos relativos** a partir da estrutura de pastas:

```text
cacapresentes-papai-noel/
├── assets/
│   ├── imagens/
│   └── sons/
├── src/               # ou arquivos .py na raiz do projeto
├── dist/              # build gerada para Windows (.exe + pasta de assets)
├── README.md
└── requirements.txt
